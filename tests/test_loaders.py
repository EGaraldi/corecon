import pytest

from corecon import get_fields
from corecon.loaders import _LoadAllVariables, _LoadDataIntoDictionaryPy


def dataset(tmp_path, layout, ndim, descriptors, axes, values, errors=None):
    source = tmp_path / "example.py"
    source.write_text(
        'dictionary_tag = "example"\n'
        'reference = url = description = ""\n'
        'extracted = upper_lim = lower_lim = False\n'
        'err_down = None\n'
        f'err_up = {errors!r}\n'
        f'data_structure = {layout!r}\n'
        f'ndim = {ndim}\n'
        f'dimensions_descriptors = {descriptors!r}\n'
        f'axes = {axes!r}\n'
        f'values = {values!r}\n',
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
