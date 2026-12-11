from copy import deepcopy

import numpy as np
import pytest

from corecon import Field, get_fields
from corecon.loaders import _LoadAllVariables, _LoadDataIntoDictionaryPy


def dataset(tmp_path, layout, ndim, descriptors, axes, values, errors=None, **metadata):
    source = tmp_path / "example.py"
    fields = dict(
        dictionary_tag="example", reference="", url="", description="", extracted=False,
        upper_lim=False, lower_lim=False, data_structure=layout, ndim=ndim,
        dimensions_descriptors=descriptors, axes=axes, values=values,
    )
    if layout != "range":
        fields.update(err_up=errors, err_down=None)
    fields.update(metadata)
    source.write_text(
        "".join(f"{name} = {value!r}\n" for name, value in fields.items()),
        encoding="utf-8",
    )
    return source


@pytest.mark.parametrize("axes", [[7.0], [[7.0]]])
def test_single_point_accepts_flat_and_column_axes(tmp_path, axes):
    source = dataset(tmp_path, "points", 1, ["redshift"], axes, [0.5])
    entries = {}
    _LoadDataIntoDictionaryPy(source, entries, "HII_fraction")
    assert entries["example"].axes.tolist() == [7.0]
    assert entries["example"].values.tolist() == [0.5]


def test_equal_length_grid_preserves_row_order(tmp_path):
    source = dataset(
        tmp_path,
        "grid",
        2,
        ["redshift", "band"],
        [[7.0, 8.0], ["a", "b"]],
        [[1.0, None], [2.0, 3.0]],
        [[0.1, 0.2], [0.3, 0.4]],
    )
    entries = {}
    _LoadDataIntoDictionaryPy(source, entries, "HII_fraction")
    entry = entries["example"]
    assert entry.axes.tolist() == [[7.0, "a"], [8.0, "a"], [8.0, "b"]]
    assert entry.values.tolist() == [1.0, 2.0, 3.0]
    assert entry.err_up.tolist() == [0.1, 0.3, 0.4]


def test_bad_shape_is_reported_and_fails_strict_loading(tmp_path, capsys):
    field_dir = tmp_path / "HII_fraction"
    field_dir.mkdir()
    dataset(field_dir, "points", 1, ["redshift"], [7.0, 8.0], [0.5, 0.6], [1, 2, 3])
    catalog = {"HII_fraction": {}}
    message = r"example.py: err_up has shape \(3,\), expected \(2,\)"
    with pytest.raises(ValueError, match=message):
        _LoadAllVariables(catalog, catalog, datapath=tmp_path, strict=True)

    _LoadAllVariables(catalog, catalog, datapath=tmp_path)
    assert "example.py: err_up has shape (3,), expected (2,)" in capsys.readouterr().out


def test_bundled_catalog_loads_strictly():
    catalog = {field: {} for field in get_fields()}
    _LoadAllVariables(catalog, catalog, strict=True)
    for field, entries in catalog.items():
        for tag, entry in entries.items():
            assert str(entry.url).startswith(("http://", "https://")), f"{field}/{tag}: invalid URL {entry.url!r}"
            assert str(entry.reference).strip(), f"{field}/{tag}: empty reference"
            assert not (entry.upper_lim & entry.lower_lim).any(), f"{field}/{tag}: both upper_lim and lower_lim set"
            for attr in ("err_up", "err_down", "err_up2", "err_down2", "err_left", "err_right"):
                arr = getattr(entry, attr, None)
                if arr is not None:
                    try:
                        vals = np.asarray(arr, dtype=float)
                    except (TypeError, ValueError):
                        continue
                    assert not (vals < 0).any(), f"{field}/{tag}: negative values in {attr}"
            if field in ("HII_fraction", "HeIII_fraction"):
                vals = np.asarray(entry.values, dtype=float)
                assert ((vals >= 0) & (vals <= 1)).all(), f"{field}/{tag}: fraction outside [0, 1]"


@pytest.mark.parametrize(
    "descriptors, axes",
    [
        ([], []),
        (["redshift"], [7]),
        (["redshift"], [[7]]),
        (["redshift", "band"], [[7, "a"]]),
    ],
)
def test_range_loads_one_pair_per_point(tmp_path, descriptors, axes):
    source = dataset(tmp_path, "range", len(descriptors), descriptors, axes, [[0.4, 0.5]])
    entries = {}
    _LoadDataIntoDictionaryPy(source, entries, "HII_fraction")
    entry = entries["example"]
    assert entry.data_structure == "range"
    assert not hasattr(entry, "constraint_type")
    assert entry.values.tolist() == [[0.4, 0.5]]
    assert entry.HII_fraction is entry.values
    assert not hasattr(entry, "err_up") and not hasattr(entry, "err_down")
    assert "data_structure         = range" in str(entry)
    assert entry == deepcopy(entry)
    entry.nan_to_values("all", 0)
    assert entry.limit_confidence_level.tolist() == [0]
    with pytest.raises(ValueError, match="no vertical errors"):
        entry.swap_errors()
    with pytest.raises(ValueError, match="no vertical errors"):
        entry.set_lim_errors(0.1)


def test_range_filters_keep_bounds_and_metadata_aligned(tmp_path):
    source = dataset(
        tmp_path, "range", 2, ["redshift", "band"], [[7, "a"], [8, "a"], [8, "b"]],
        [[0.1, 0.2], [0.4, 0.5], [0.7, 0.8]],
        upper_lim=[False, True, False], lower_lim=[True, False, False], err_left=[1, 3, 4],
        err_right=0.1, err_up2=0.05, limit_confidence_level=[0.5, 0.7, 0.9],
        note=["first", "second", "third"],
    )
    entries = Field()
    _LoadDataIntoDictionaryPy(source, entries, "HII_fraction")
    entry = entries["example"]
    assert entry.values.tolist() == [[0.1, 0.2], [0.4, 0.5], [0.7, 0.8]]
    assert entry.axes.tolist() == [[7, "a"], [8, "a"], [8, "b"]]
    assert entry.err_left.tolist() == [1, 3, 4]
    assert entry.err_right.tolist() == [0.1, 0.1, 0.1]
    assert entry.err_up2.tolist() == [0.05, 0.05, 0.05]

    sliced = entries.filter_by_redshift_range(8, 9)["example"]
    assert sliced.values.tolist() == [[0.4, 0.5], [0.7, 0.8]]
    assert sliced.HII_fraction is sliced.values
    assert sliced.limit_confidence_level.tolist() == [0.7, 0.9]
    assert sliced.note.tolist() == ["second", "third"]
    assert entries.get_upper_limits()["example"].err_left.tolist() == [3]
    assert entries.get_lower_limits()["example"].values.tolist() == [[0.1, 0.2]]
    assert entry != sliced


@pytest.mark.parametrize(
    "descriptors, axes, values, message",
    [
        (["redshift"], [[7, 8]], [[0.1, 0.2], [0.4, 0.5]], "axes has shape"),
        (
            ["redshift", "band"], [[7, 8], ["a", "b"]],
            [[[0.1, 0.2], [0.3, 0.4]], [[0.4, 0.5], [0.7, 0.8]]], "values has shape",
        ),
    ],
)
def test_range_rejects_grids(tmp_path, descriptors, axes, values, message):
    source = dataset(tmp_path, "range", len(descriptors), descriptors, axes, values)
    with pytest.raises(ValueError, match=message):
        _LoadDataIntoDictionaryPy(source, {}, "HII_fraction")


@pytest.mark.parametrize(
    "values, message",
    [
        ([0.2], "values has shape"),
        ([[0.2, 0.4, 0.6]], "values has shape"),
        ([[0.4, 0.2]], "finite bounds with lower < upper"),
        ([[0.4, 0.4]], "finite bounds with lower < upper"),
        ([[None, 0.4]], "finite bounds with lower < upper"),
        ([[None, None]], "finite bounds with lower < upper"),
        ([[0.2, "inf"]], "finite bounds with lower < upper"),
    ],
)
def test_range_rejects_invalid_pairs(tmp_path, values, message):
    source = dataset(tmp_path, "range", 1, ["redshift"], [7], values)
    with pytest.raises(ValueError, match=rf"example\.py: .*{message}"):
        _LoadDataIntoDictionaryPy(source, {}, "HII_fraction")


@pytest.mark.parametrize("name", ["err_up", "err_down"])
def test_range_rejects_vertical_error_fields(tmp_path, name):
    source = dataset(tmp_path, "range", 0, [], [], [[0.2, 0.4]], **{name: None})
    with pytest.raises(ValueError, match=f"example.py: {name} is not allowed"):
        _LoadDataIntoDictionaryPy(source, {}, "HII_fraction")


def test_scalar_layout_still_rejects_trailing_dimension(tmp_path):
    source = dataset(tmp_path, "points", 1, ["redshift"], [7], [[0.2, 0.4]])
    with pytest.raises(ValueError, match=r"example.py: values has shape \(1, 2\), expected \(1,\)"):
        _LoadDataIntoDictionaryPy(source, {}, "HII_fraction")
