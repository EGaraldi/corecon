.. _UsingCoReCon:

Using CoReCon
^^^^^^^^^^^^^

Installation
""""""""""""
CoReCon is still in the beta-testing phase. If you want to try it out, 
it can be installed as a python module, using:

.. code-block:: bash

    pip install corecon

Tutorial
""""""""
For an introduction on how to use CoReCon, check :ref:`Tutorial`.


Updating the catalog
""""""""""""""""""""

Importing CoReCon loads the bundled data without a network connection. To load
a released catalog into the current Python session, call ``corecon.update_data()``.
This selects the latest GitHub release. For reproducible results, pass a specific
release tag, for example ``corecon.update_data(tag="v1.5.0")`` once that tag is
published with a catalog. Each new Python session starts with the bundled data.

The release must have a ``data.zip`` asset. CoReCon checks the ZIP against the
SHA-256 digest in GitHub's release metadata before loading it. The current
catalog remains available if the release has no catalog asset or validation fails.

When publishing a release, regenerate the data archive from the dataset sources,
run ``python corecon/data/check_data_archive.py`` from the repository root,
and attach the verified ``corecon/data/data.zip`` to the GitHub release as
``data.zip``. GitHub supplies the asset digest in the release metadata.


