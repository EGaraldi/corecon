"""Verify that the checked-in archive matches its dataset sources."""

from collections import Counter
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def archive_differences(data_dir):
    sources = {
        path.relative_to(data_dir).as_posix(): path
        for path in data_dir.glob("*/*.py")
        if path.name != "__init__.py" and not path.parent.name.startswith("__")
    }
    with ZipFile(data_dir / "data.zip") as archive:
        members = Counter(archive.namelist())
        differences = []
        differences.extend(f"Missing from archive: {name}" for name in sorted(sources.keys() - members.keys()))
        differences.extend(f"Unexpected archive member: {name}" for name in sorted(members.keys() - sources.keys()))
        for name, count in sorted(members.items()):
            if count > 1:
                differences.append(f"Duplicate archive member: {name}")
            elif name in sources and archive.read(name) != sources[name].read_bytes():
                differences.append(f"Contents differ: {name}")
    return differences


if __name__ == "__main__":
    try:
        differences = archive_differences(Path(__file__).resolve().parent)
    except (OSError, BadZipFile) as exc:
        raise SystemExit(f"Cannot check data.zip: {exc}") from exc
    if differences:
        raise SystemExit("\n".join(differences + ["Regenerate corecon/data/data.zip from the dataset sources."]))
