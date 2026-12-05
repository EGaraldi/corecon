from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

import corecon


def test_catalog_update_is_transactional(tmp_path, monkeypatch):
    updates = corecon._check_data_updates.__module__
    monkeypatch.setattr(f"{updates}.__file__", str(tmp_path / "check_updates.py"))
    monkeypatch.setattr(corecon, "__fields__", ["HII_fraction"])
    monkeypatch.setattr(corecon, "__dicts__", corecon._load_catalog())

    filenames = ["Bolan_et_al_2022.py", "Tilvi_et_al_2014.py"]
    data_dir = Path(corecon.__file__).parent / "data" / "HII_fraction"
    bundled = {name: (data_dir / name).read_bytes() for name in filenames}
    snapshot = tmp_path / "updated_data.zip"
    initial_catalog = corecon.__dicts__
    with ZipFile(snapshot, "w") as archive:
        for name, contents in bundled.items():
            archive.writestr(f"HII_fraction/{name}", contents)
    old_snapshot = snapshot.read_bytes()

    download = tmp_path / "download.zip"
    monkeypatch.setattr(f"{updates}.urlretrieve", lambda url, path: copyfile(download, path))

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
