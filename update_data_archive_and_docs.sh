#!/usr/bin/env bash
set -e

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
python corecon/data/make_data_archive.py
bash docs/prepare_build_docs.sh
