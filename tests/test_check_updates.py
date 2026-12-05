from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import corecon
from corecon.data.check_data_archive import archive_differences


def test_import_uses_bundled_data_without_network():
    subprocess.run(
        [sys.executable, "-B", "-c", """
import urllib.request

def fail_if_called(*args, **kwargs):
    raise AssertionError("CoReCon made a network request during import")

urllib.request.urlopen = urllib.request.urlretrieve = fail_if_called
import corecon
assert 0.56 in corecon.get_field("HII_fraction")["Bolan et al. 2022"].values
"""],
        cwd=Path(corecon.__file__).resolve().parents[1],
        check=True,
    )


def test_catalog_update_is_transactional(tmp_path, monkeypatch, capsys):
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
    tag = "v2.0.0"
    expected_urls = []
    bad_checksum = False

    def open_release(url, timeout):
        expected_urls.append(url)
        data = download.read_bytes()
        if url.startswith("https://api.github.com/"):
            checksum = sha256(b"wrong").hexdigest() if bad_checksum else sha256(data).hexdigest()
            return BytesIO(json.dumps({
                "tag_name": tag,
                "assets": [{"name": "data.zip", "digest": f"sha256:{checksum}"}],
            }).encode())
        return BytesIO(data)

    monkeypatch.setattr(f"{updates}.urlopen", open_release)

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
    bad_checksum = True
    corecon.update_data(tag=tag)
    assert "SHA-256 checksum mismatch" in capsys.readouterr().out
    assert snapshot.read_bytes() == old_snapshot
    assert corecon.__dicts__ is initial_catalog

    bad_checksum = False
    corecon.update_data(tag=tag)
    assert expected_urls[-2:] == [
        f"https://api.github.com/repos/EGaraldi/corecon/releases/tags/{tag}",
        f"https://github.com/EGaraldi/corecon/releases/download/{tag}/data.zip",
    ]
    assert expected_urls[0] == "https://api.github.com/repos/EGaraldi/corecon/releases/latest"
    assert snapshot.read_bytes() == download.read_bytes()
    assert set(corecon.get_field("HII_fraction")) == {"Bolan et al. 2022"}
    assert {name: (data_dir / name).read_bytes() for name in filenames} == bundled


def test_archive_parity_detects_divergence(tmp_path):
    field = tmp_path / "field"
    field.mkdir()
    dataset = field / "study.py"
    dataset.write_text("original", encoding="utf-8")
    archive_path = tmp_path / "data.zip"
    with ZipFile(archive_path, "w") as archive:
        archive.write(dataset, "field/study.py")
    assert archive_differences(tmp_path) == []

    dataset.write_text("different", encoding="utf-8")
    (field / "new.py").touch()
    with ZipFile(archive_path, "a") as archive:
        archive.writestr("field/removed.py", "removed")
    assert archive_differences(tmp_path) == [
        "Missing from archive: field/new.py",
        "Unexpected archive member: field/removed.py",
        "Contents differ: field/study.py",
    ]
