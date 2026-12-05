![](logo.png)

[![DOI](https://zenodo.org/badge/224433919.svg)](https://zenodo.org/badge/latestdoi/224433919)
[![DOI](https://joss.theoj.org/papers/10.21105/joss.05407/status.svg)](https://doi.org/10.21105/joss.05407)
![unit-tests](https://github.com/EGaraldi/corecon/actions/workflows/unit-tests.yml/badge.svg)


CoReCon: open collection of Reionization Constraints
====================================================

**CoReCon** is an open collection of constraints on various physical
quantities linked to the *Epoch of Reionization (EoR)*.

It is built to be easily complemented by contribution from the scientific
community, thanks to a simple data form that supports two different ways of
input data.

CoReCon takes care of loading and interpreting the data, and presenting them
in an organic and ready-to-use way. It also implement simple slicing capabilities,
which allow to perform simple data filtering.

See https://corecon.readthedocs.io/en/latest/ for the latest documentation.

## Regenerating the data archive and documentation

From the repository root, install the development dependencies and Plotly,
then regenerate the archive, field pages, and interactive plots.

```bash
python -m pip install -r requirements.txt plotly
bash update_data_archive_and_docs.sh
```

Review the generated files with `git status` before staging them.
