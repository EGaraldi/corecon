from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

import pytest

import corecon


def test_catalog_update_is_transactional(tmp_path, monkeypatch):
    updates = corecon._check_data_updates.__module__
    monkeypatch.setattr(f"{updates}.__file__", str(tmp_path / "check_updates.py"))
    monkeypatch.setattr(corecon, "__fields__", ["HII_fraction"])
    monkeypatch.setattr(corecon, "__dicts__", corecon._load_catalog())

    filenames = ["Bolan_et_al_2022.py", "Tilvi_et_al_2014.py"]
    data_dir = Path(corecon.__file__).parent / "data" / "HII_fraction"
    bundled = {name: (data_dir / name).read_bytes() for name in filenames}
    snapshot = tmp_path / "updated_data-v2.zip"
    initial_catalog = corecon.__dicts__
    with ZipFile(snapshot, "w") as archive:
        for name, contents in bundled.items():
            archive.writestr(f"HII_fraction/{name}", contents)
    old_snapshot = snapshot.read_bytes()

    download = tmp_path / "download.zip"

    def download_catalog(url, path):
        assert url.endswith("/data-v2.zip")
        copyfile(download, path)

    monkeypatch.setattr(f"{updates}.urlretrieve", download_catalog)

    download.write_bytes(b"incomplete download")
    corecon.update_data()
    assert snapshot.read_bytes() == old_snapshot
    assert corecon.__dicts__ is initial_catalog

    with ZipFile(download, "w") as archive:
        archive.writestr("HII_fraction/invalid.py", "invalid dataset")
    corecon.update_data()
    assert snapshot.read_bytes() == old_snapshot
    assert corecon.__dicts__ is initial_catalog

    with ZipFile(download, "w") as archive:
        archive.writestr(f"HII_fraction/{filenames[0]}", bundled[filenames[0]])
    corecon.update_data()
    assert snapshot.read_bytes() == download.read_bytes()
    assert set(corecon.get_field("HII_fraction")) == {"Bolan et al. 2022"}
    assert list(corecon._load_cached_data(corecon._load_catalog)["HII_fraction"]) == ["Bolan et al. 2022"]
    assert {name: (data_dir / name).read_bytes() for name in filenames} == bundled


def test_skip_update_loads_local_data_even_with_cached_archive(tmp_path, monkeypatch):
    updates = corecon._check_data_updates.__module__
    monkeypatch.setattr(f"{updates}.__file__", str(tmp_path / "check_updates.py"))
    snapshot = tmp_path / "updated_data-v2.zip"
    snapshot.touch()
    (tmp_path / "skip_update").touch()

    assert corecon._load_cached_data(lambda archive=None: archive) is None
    assert snapshot.is_file()


def test_legacy_cache_does_not_hide_bundled_ranges(tmp_path, monkeypatch):
    updates = corecon._check_data_updates.__module__
    monkeypatch.setattr(f"{updates}.__file__", str(tmp_path / "check_updates.py"))
    (tmp_path / "updated_data.zip").touch()

    catalog = corecon._load_cached_data(corecon._load_catalog)
    assert catalog["HII_fraction"]["Jones et al. 2024"].values.tolist() == [[0.30, 0.80]]


def test_range_archive_matches_bundled_datasets():
    data_dir = Path(corecon.__file__).parent / "data"
    archive_path = data_dir / "data-v2.zip"
    if not archive_path.is_file() and not (data_dir.parents[1] / ".git").exists():
        pytest.skip("The catalog update archive is tracked in the repository.")
    sources = {
        path.relative_to(data_dir).as_posix(): path
        for path in data_dir.glob("*/*.py")
        if path.name != "__init__.py"
    }
    with ZipFile(archive_path) as archive:
        assert sorted(archive.namelist()) == sorted(sources)
        for name, path in sources.items():
            assert archive.read(name) == path.read_bytes(), name
