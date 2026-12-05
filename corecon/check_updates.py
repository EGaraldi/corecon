import os
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time
from urllib.request import urlretrieve


def _check_data_updates(load_catalog, force=False, silent=False):
    basepath = Path(__file__).parent
    snapshot = basepath / "updated_data.zip"
    if (basepath / "skip_update").is_file():
        return None

    try:
        if not force and snapshot.is_file() and time() - snapshot.stat().st_mtime < 86400:
            return None

        if not silent:
            print("Updating available data...")
        url = "https://raw.githubusercontent.com/EGaraldi/corecon/master/corecon/data/data.zip"

        # Stage the replacement beside its destination so activation is atomic.
        with TemporaryDirectory(dir=basepath) as staging:
            archive = Path(staging) / "data.zip"
            urlretrieve(url, archive)
            catalog = load_catalog(archive)
            os.replace(archive, snapshot)

        return catalog
    except Exception as exc:
        print(f"WARNING: Could not update the catalog: {exc}")
        return None


def _load_cached_data(load_catalog):
    snapshot = Path(__file__).with_name("updated_data.zip")
    if snapshot.is_file():
        try:
            return load_catalog(snapshot)
        except Exception as exc:
            print(f"WARNING: Could not load the cached catalog: {exc}")
    return load_catalog()
