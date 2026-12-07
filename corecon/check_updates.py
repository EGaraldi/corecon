from hashlib import sha256
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote
from urllib.request import urlopen


def _check_data_updates(load_catalog, tag=None):
    basepath = Path(__file__).parent
    snapshot = basepath / "updated_data.zip"

    try:
        repo = "EGaraldi/corecon"
        release_ref = "latest" if tag is None else f"tags/{quote(tag, safe='')}"
        with urlopen(f"https://api.github.com/repos/{repo}/releases/{release_ref}", timeout=30) as response:
            release = json.load(response)
        release_tag = release["tag_name"]
        if tag is not None and release_tag != tag:
            raise ValueError(f"Expected release {tag}, received {release_tag}")
        asset = next((asset for asset in release["assets"] if asset["name"] == "data.zip"), None)
        digest = asset.get("digest") if asset else None
        if not isinstance(digest, str) or not digest.startswith("sha256:"):
            raise ValueError(f"Release {release_tag} has no SHA-256 digest for data.zip")
        url = f"https://github.com/{repo}/releases/download/{quote(release_tag, safe='')}/data.zip"
        print(f"Updating available data from {release_tag}...")

        # Stage the replacement beside its destination so activation is atomic.
        with TemporaryDirectory(dir=basepath) as staging:
            archive = Path(staging) / "data.zip"
            checksum = sha256()
            with urlopen(url, timeout=30) as response, archive.open("wb") as output:
                for chunk in iter(lambda: response.read(64 * 1024), b""):
                    checksum.update(chunk)
                    output.write(chunk)
            if f"sha256:{checksum.hexdigest()}" != digest:
                raise ValueError(f"SHA-256 checksum mismatch for {release_tag}/data.zip")
            catalog = load_catalog(archive)
            os.replace(archive, snapshot)

        return catalog
    except Exception as exc:
        print(f"WARNING: Could not update the catalog: {exc}")
        return None
