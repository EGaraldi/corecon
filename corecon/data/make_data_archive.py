from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

data_dir = Path(__file__).resolve().parent
# Older clients still download data.zip and cannot load range datasets.
archive_name = "data-v2.zip"
with TemporaryDirectory(dir=data_dir) as temporary_dir:
    archive_path = Path(temporary_dir) / archive_name
    with ZipFile(archive_path, "w") as archive:
        for dataset in sorted(data_dir.glob("*/*.py")):
            if dataset.name != "__init__.py" and dataset.is_file():
                archive.write(dataset, dataset.relative_to(data_dir))
    archive_path.replace(data_dir / archive_name)
