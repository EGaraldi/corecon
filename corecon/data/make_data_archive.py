from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

data_dir = Path(__file__).resolve().parent
with TemporaryDirectory(dir=data_dir) as temporary_dir:
    archive_path = Path(temporary_dir) / "data.zip"
    with ZipFile(archive_path, "w") as archive:
        for dataset in sorted(data_dir.glob("*/*.py")):
            if dataset.name != "__init__.py" and dataset.is_file():
                archive.write(dataset, dataset.relative_to(data_dir))
    archive_path.replace(data_dir / "data.zip")
