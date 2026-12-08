import itertools
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

from .DataEntryClass import DataEntry

def _LoadDataIntoDictionary(filepath, dictionary, parent_field):
                
    if filepath.endswith(".py"):
        _LoadDataIntoDictionaryPy(filepath, dictionary, parent_field)
    elif filepath.endswith(".ecsv"):
        _LoadDataIntoDictionaryECSV(filepath, dictionary,parent_field)



def _LoadDataIntoDictionaryPy(filepath, dictionary, parent_field):

    def check_shape(name, array, expected):
        if array.shape != expected:
            raise ValueError(f"{filepath}: {name} has shape {array.shape}, expected {expected}")

    variables = {}
    with open(filepath, "r") as f:
        exec(f.read(), globals(), variables)

    dictionary_tag = variables.pop("dictionary_tag")
    reference = variables.pop("reference")
    url = variables.pop("url")
    description = variables.pop("description")
    data_structure = variables.pop("data_structure")
    is_range = data_structure == "range"
    extracted = variables.pop("extracted")
    ndim = int(variables.pop("ndim"))
    dimensions_descriptors = np.asarray(variables.pop("dimensions_descriptors"))
    check_shape("dimensions_descriptors", dimensions_descriptors, (ndim,))
    if data_structure not in ("grid", "points", "range"):
        raise ValueError(f"{filepath}: data_structure must be 'grid', 'points', or 'range', got {data_structure!r}")

    raw_axes = variables.pop("axes")
    raw_values = variables.pop("values")
    is_grid = data_structure == "grid"
    if is_range and ndim > 1:
        try:
            raw_values = np.asarray(raw_values, dtype=float)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{filepath}: values must contain numeric range pairs: {exc}") from exc
        is_grid = raw_values.ndim > 2
    if ndim > 1 and is_grid:
        try:
            grid_axes = [np.asarray(axis, dtype=object) for axis in raw_axes]
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{filepath}: axes must contain {ndim} grid axes") from exc
        if len(grid_axes) != ndim:
            raise ValueError(f"{filepath}: axes must contain {ndim} grid axes, got {len(grid_axes)}")
        for index, axis in enumerate(grid_axes):
            if axis.ndim != 1:
                raise ValueError(f"{filepath}: axes[{index}] has shape {axis.shape}, expected a 1D axis")
        point_shape = tuple(len(axis) for axis in grid_axes)
    else:
        axes = np.asarray(raw_axes, dtype=object)
        if ndim == 0:
            check_shape("axes", axes, (0,))
            point_shape = (1,)
        elif ndim == 1:
            if axes.ndim == 2:
                if (is_grid or is_range) and axes.shape[0] == 1:
                    axes = axes[0]
                    is_grid = True
                elif not is_grid and axes.shape[1] == 1:
                    axes = axes[:, 0]
            if axes.ndim != 1:
                raise ValueError(f"{filepath}: axes has shape {axes.shape}, expected a 1D axis")
            point_shape = axes.shape
        else:
            if axes.ndim != 2 or axes.shape[1] != ndim:
                raise ValueError(f"{filepath}: axes has shape {axes.shape}, expected (Npts, {ndim})")
            point_shape = axes.shape[:1]

    def read_array(name, data, dtype, expand=False, preserve_rows=False, trailing_shape=()):
        shape = point_shape + trailing_shape
        try:
            array = np.asarray(data, dtype=dtype)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{filepath}: {name} must have shape {shape}: {exc}") from exc
        if expand and array.size == 1:
            array = np.full(point_shape, array.item(), dtype=array.dtype)
        if preserve_rows and array.ndim > 1:
            if array.shape[0] != point_shape[0]:
                raise ValueError(
                    f"{filepath}: {name} has shape {array.shape}, expected {point_shape[0]} rows"
                )
            return array
        check_shape(name, array, shape)
        if trailing_shape:
            return array.reshape(-1, *trailing_shape)
        return array.ravel()

    values = read_array("values", raw_values, float, trailing_shape=(2,) if is_range else ())
    arrays = {}
    for name in ("err_up", "err_down"):
        if is_range:
            if name in variables:
                raise ValueError(f"{filepath}: {name} is not allowed for range constraints")
        else:
            arrays[name] = read_array(name, variables.pop(name), float, expand=True)
    for name in ("upper_lim", "lower_lim"):
        arrays[name] = read_array(name, variables.pop(name), bool, expand=True)
    confidence = variables.pop("limit_confidence_level", np.nan)
    arrays["limit_confidence_level"] = read_array(
        "limit_confidence_level", confidence, float, expand=True
    )

    extra_data = {}
    preserve_rows = ndim == 0 or (ndim > 1 and not is_grid)
    for name, data in variables.items():
        array = read_array(name, data, object, expand=True, preserve_rows=preserve_rows)
        try:
            array = array.astype(np.float64)
        except ValueError:
            pass
        extra_data[name] = array

    if ndim > 1 and is_grid:
        axes = np.empty((len(values), ndim), dtype=object)
        for index, point in enumerate(itertools.product(*grid_axes)):
            axes[index] = point

    if not is_range:
        valid = ~np.isnan(values)
    elif is_grid and ndim > 0:
        valid = ~np.isnan(values).all(axis=1)
    else:
        valid = slice(None)
    try:
        dictionary[dictionary_tag] = DataEntry(
            reference=reference,
            parent_field=parent_field,
            description=description,
            url=url,
            ndim=ndim,
            dimensions_descriptors=dimensions_descriptors,
            extracted=extracted,
            axes=axes[valid] if ndim > 0 else axes,
            values=values[valid],
            data_structure=data_structure if is_range else None,
            extra_data={name: array[valid] for name, array in extra_data.items()},
            **{name: array[valid] for name, array in arrays.items()},
        )
    except ValueError as exc:
        raise ValueError(f"{filepath}: {exc}") from exc


def _LoadDataIntoDictionaryECSV(filepath, dictionary, parent_field):
    raise NotImplementedError      


def _LoadArchive(archive, fields, dicts):
    with TemporaryDirectory() as staging, ZipFile(archive) as snapshot:
        bad_member = snapshot.testzip()
        if bad_member is not None:
            raise ValueError(f"Corrupt archive member: {bad_member}")
        for member in snapshot.infolist():
            field, _, filename = member.filename.partition("/")
            if field not in fields or "/" in filename or "\\" in filename or Path(filename).name != filename:
                continue
            if not filename.endswith(".py") or filename == "__init__.py":
                continue
            target = Path(staging, field, filename)
            if target.exists():
                raise ValueError(f"Duplicate archive member: {member.filename}")
            target.parent.mkdir(exist_ok=True)
            target.write_bytes(snapshot.read(member))
        _LoadAllVariables(fields, dicts, datapath=staging, strict=True)


def _LoadAllVariables(fields, dicts, *, datapath=None, strict=False):
    if datapath is None:
        datapath = os.path.join(os.path.dirname(__file__), "data")
    for field in fields:
        fieldpath = os.path.join(datapath, field)
        if strict and not os.path.isdir(fieldpath):
            raise ValueError(f"Archive contains no datasets for {field}")
        files = [i for i in os.listdir(fieldpath) if i.endswith(".py")]
        for filename in files:
            if filename=='__init__.py':
                continue
            filepath = os.path.join(fieldpath, filename)
            try:
                _LoadDataIntoDictionary(filepath, dicts[field], field)
            except Exception as exc:
                if strict:
                    raise ValueError(f"Cannot load {field}/{filename}: {exc}") from exc
                print(f"WARNING: Cannot load {field}/{filename}: {exc}. Skipping it.")
        if strict and not dicts[field]:
            raise ValueError(f"Archive contains no datasets for {field}")
