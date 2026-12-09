import os
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time
from urllib.request import urlretrieve


_CATALOG_ARCHIVE = "data-v2.zip"
_CATALOG_CACHE = "updated_data-v2.zip"


def _check_data_updates(load_catalog, force=False, silent=False):
    basepath = Path(__file__).parent
    snapshot = basepath / _CATALOG_CACHE
    if (basepath / "skip_update").is_file():
        return None

    try:
        if not force and snapshot.is_file() and time() - snapshot.stat().st_mtime < 86400:
            return None

        if not silent:
            print("Updating available data...")
        url = f"https://raw.githubusercontent.com/EGaraldi/corecon/master/corecon/data/{_CATALOG_ARCHIVE}"

        # Stage the replacement beside its destination so activation is atomic.
        with TemporaryDirectory(dir=basepath) as staging:
            archive = Path(staging) / _CATALOG_ARCHIVE
            urlretrieve(url, archive)
            catalog = load_catalog(archive)
            os.replace(archive, snapshot)

        return catalog
    except Exception as exc:
        print(f"WARNING: Could not update the catalog: {exc}")
        return None


def _load_cached_data(load_catalog):
    snapshot = Path(__file__).with_name(_CATALOG_CACHE)
    if snapshot.is_file() and not snapshot.with_name("skip_update").is_file():
        try:
            return load_catalog(snapshot)
        except Exception as exc:
            print(f"WARNING: Could not load the cached catalog: {exc}")
    return load_catalog()
