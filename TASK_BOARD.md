# CoReCon audit task board

## How to claim and close a task

1. Pick an unchecked `Ready` task whose prerequisites are `Done`. A dependent task can start from verified prerequisite commits on pushed branches while their pull requests are pending. Coordinate claims in the shared checkout so only one agent edits this board at a time. Reread the card, set it to `Ongoing`, and add your agent name as owner before starting.
2. Check the scope of other `Ongoing` tasks before editing. If you need to touch the same code or generated files, agree on the order with the other owner. Record status on this shared board even if you work in a separate checkout.
3. Run the task’s checks. Record the result and any follow-up on its card, set the status to `Done`, and tick the box. If blocked, leave the box unchecked and record what’s needed. To release a task for someone else, set it back to `Ready` and clear the owner.

Use temporary copies and local archive fixtures for updater tests. Until CRC-02 lands, disable automatic updates when running unrelated checks against a source checkout. Run `pytest --disable-pytest-warnings tests` for Python changes.

## Correctness and reproducibility

- [x] **CRC-01 — Make data updates transactional**
  - Status `Done` · Owner `crc01`
  - Progress · All 19 tests passed, including rollback and removal checks. Pushed as `eb3aca9`. [PR #39](https://github.com/EGaraldi/corecon/pull/39) is open.
  - Stage the download and extraction, validate and load the replacement into fresh dictionaries, then activate it. Preserve the previous files and catalog on failure. Scope includes `corecon/check_updates.py`, `corecon/loaders.py`, and the reload in `corecon/__init__.py`.
  - Check that a corrupt or invalid archive leaves the current catalog usable and that a valid update removes a study absent from the new snapshot.

- [x] **CRC-02 — Make updates explicit and reproducible**
  - Status `Done` · Owner `crc02` · Depends on CRC-01
  - Progress · All 21 tests passed and ZIP parity found and cleared the 13 stale members in scratch. [PR #42](https://github.com/EGaraldi/corecon/pull/42) is stacked on CRC-01. The first release needs a verified ZIP attached.
  - Load bundled datasets on import. Keep `update_data()` for explicit updates using a versioned archive and a checksum from release metadata. Update the usage docs and add a command that compares archive members and contents with the dataset sources. CRC-15 refreshes the checked-in archive and enables the check in CI.
  - Check that import works with networking disabled and leaves the bundled files untouched. Verify that a mismatched checksum is rejected and the archive check detects stale data.

- [x] **CRC-03 — Declare PyYAML and test the installed package**
  - Status `Done` · Owner `crc03`
  - Progress · Clean wheel import, 18 tests, and focused Sphinx autodoc passed. [PR #40](https://github.com/EGaraldi/corecon/pull/40) is open at `1ff77b5`. CI passed on Python 3.9, 3.10, 3.11, and 3.12.
  - Declare `PyYAML>=6.0` in `pyproject.toml`, install the package in the Read the Docs build, and add a clean wheel smoke test to CI.
  - Build and install the wheel into a clean environment, import it outside the checkout, and confirm that Sphinx can load the API for autodoc.

- [x] **CRC-04 — Keep filtered arrays aligned**
  - Status `Done` · Owner `crc04`
  - Progress · All 20 tests passed with startup updates disabled. Pushed as `2dc4f4b`. [PR #41](https://github.com/EGaraldi/corecon/pull/41) is open. Follow-up `7a8fa72` keeps standalone CI on bundled data.
  - Use one row-slicing operation for the redshift and limit filters in `FieldClass.py`. Apply the mask to every per-point array, including confidence levels and extras, and preserve empty axes for zero-dimensional entries. Keep named attributes aligned with the slice.
  - Check that the Bolan `7 <= z < 8` slice has one value and one confidence entry, that both limit filters preserve alignment, and that a zero-dimensional limit can be selected.

- [x] **CRC-05 — Correct plotted uncertainties**
  - Status `Done` · Owner `crc05`
  - Progress · 18 tests and 22 trial plots passed. Pushed as `24ce9a9`. [PR #37](https://github.com/EGaraldi/corecon/pull/37) is open.
  - In `docs/plots/plot_all_plotly.py`, map `err_right` to the positive side and `err_left` to the negative side. Use errors for the coordinate actually plotted and include error endpoints in the displayed range. Generate trial plots in a temporary copy. CRC-15 refreshes the checked-in plots.
  - Check that Kageura’s first point shows `+0.49 / −0.40` and the last error bar reaches `z = 14.18` within the visible range.

- [x] **CRC-06 — Accept documented data layouts and expose load failures**
  - Status `Done` · Owner `crc06` · Depends on CRC-01
  - Progress · 24 tests passed and all 227 studies matched the previous catalog. [PR #45](https://github.com/EGaraldi/corecon/pull/45) is stacked on CRC-01.
  - In `corecon/loaders.py`, accept flat and single-column axes for one-dimensional points and keep grid axes as separate sequences. Replace shape assertions with errors that identify the file, array, and expected shape. Make the CI catalog check fail on skipped datasets.
  - Load a single-point 1D entry and an equal-length 2D grid, then check all bundled entries. Verify that a malformed shape reports a usable error.

## API and maintenance

- [x] **CRC-07 — Preserve field metadata and catch merge collisions**
  - Status `Done` · Owner `crc07` · Depends on CRC-04
  - Progress · 23 tests passed. [PR #43](https://github.com/EGaraldi/corecon/pull/43) is stacked on CRC-04.
  - Preserve symbol, description, units, and remarks in every `Field` filter. Detect shared study keys before `Field + Field` merges entries and report the collisions.
  - Check that a filtered UVLF field retains its units and that merging HII fraction with mean free path reports the shared Gaikwad key.

- [x] **CRC-08 — Keep named attributes tied to their source arrays**
  - Status `Done` · Owner `crc08` · Depends on CRC-04
  - Progress · 22 tests passed, including writable aliases and catalog isolation. [PR #44](https://github.com/EGaraldi/corecon/pull/44) is stacked on CRC-04.
  - In `DataEntryClass.py`, derive named attributes such as `HII_fraction` and `redshift` from current `values` and `axes`. Keep supported assignment through those names consistent with the underlying arrays. Update the shared slicer as needed.
  - Check reassignment and in-place edits on retrieved and filtered entries. Verify that editing a returned entry leaves the catalog unchanged.

- [x] **CRC-09 — Separate artifact generation from publishing**
  - Status `Done` · Owner `crc09`
  - Progress · Generation, ZIP parity, failure paths, and 18 tests passed. [PR #38](https://github.com/EGaraldi/corecon/pull/38) is open.
  - Remove Git mutations from the archive generator. Keep one local command that regenerates the ZIP, field pages, and plots and stops when a generator fails. Scope includes `corecon/data/make_data_archive.py`, `update_data_archive_and_docs.sh`, and the docs build scripts and Makefile.
  - In a temporary copy, verify that a failing generator returns a nonzero exit status and that normal generation leaves the Git index and history untouched.

- [x] **CRC-10 — Fix equality and bulk NaN replacement**
  - Status `Done` · Owner `crc10`
  - Progress · 21 tests passed. [PR #48](https://github.com/EGaraldi/corecon/pull/48) is open. Follow-up `96e2d96` keeps standalone CI on bundled data.
  - Compare numeric extras with NaN-aware equality and text extras with exact equality. Restrict `nan_to_values("all", ...)` to numeric arrays, including confidence levels. Validate explicitly named targets before changing arrays.
  - Check that Bolan compares equal to itself and its copy, and that bulk replacement on Wold updates numeric arrays while preserving text metadata.

- [x] **CRC-11 — Validate constraint selections**
  - Status `Done` · Owner `crc11` · Depends on CRC-02
  - Progress · 28 tests and an optimized-Python error check passed. [PR #46](https://github.com/EGaraldi/corecon/pull/46) is stacked on CRC-02.
  - Validate that dict and YAML inputs map field names to lists of study names. Give malformed input a clear `ValueError`. Use `KeyError` for unknown field or study names and include the requested identifier.
  - Check empty YAML, a scalar study name, an unknown field, an unknown study, and a valid selection using a field alias.

## Optimization and cleanup

- [x] **CRC-12 — Copy only the requested study**
  - Status `Done` · Owner `crc12` · Depends on CRC-11
  - Progress · 29 tests passed, including copy scope and mutation isolation. [PR #49](https://github.com/EGaraldi/corecon/pull/49) is stacked on CRC-11.
  - Resolve the field alias and study key against the catalog before copying the selected `DataEntry`. Keep full-field copying for `get_field()`.
  - Check that a single-entry lookup avoids copying the whole field and that modifying the returned entry leaves later results intact.

- [x] **CRC-13 — Share Plotly across documentation plots**
  - Status `Done` · Owner `crc13` · Depends on CRC-05
  - Progress · 18 tests passed. Sphinx and Chromium verified embedded and standalone plots under a URL prefix. [PR #47](https://github.com/EGaraldi/corecon/pull/47) is stacked on CRC-05.
  - Use one local Plotly JavaScript bundle for both embedded and standalone plots. Check path resolution from the built docs under a URL prefix. CRC-15 refreshes the checked-in output.
  - Build the docs in a temporary copy and verify that both plot paths render with the shared bundle and that the generated plot files no longer embed copies of it.

- [x] **CRC-14 — Remove the byte-identical McLeod dataset duplicate**
  - Status `Done` · Owner `crc14`
  - Progress · 18 tests passed, and byte comparison plus public lookup confirmed the duplicate could be removed. [PR #50](https://github.com/EGaraldi/corecon/pull/50) is open.
  - In `corecon/data/UV_luminosity_density/`, retain `McLeod_et_al_2023.py` and remove its duplicate `Donnan_et_al_2023.py`. CRC-15 refreshes the archive and docs from the resulting catalog.
  - Verify that `McLeod et al. 2023` still resolves to the same values and appears once in the field.

## Integration

- [x] **CRC-15 — Refresh generated artifacts and verify the full result**
  - Status `Done` · Owner `crc15` · Depends on CRC-01 through CRC-14
  - Progress · 44 tests, ZIP parity, clean wheel, Sphinx HTML, and both Chromium plot views passed on the integrated tree. [PR #51](https://github.com/EGaraldi/corecon/pull/51) contains all 14 task heads. Its Python 3.9 through 3.12 and Paper Draft jobs passed.
  - Regenerate the archive, field pages, plots, and shared JavaScript bundle from the integrated sources using CRC-09’s generator. Review the generated diff before marking the board complete.
  - Run the ZIP parity check and enable it in CI. Run the full test suite, smoke-test the installed wheel, and build the docs. Verify a representative embedded plot and its standalone page.
