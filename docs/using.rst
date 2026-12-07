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

Catalog updates
"""""""""""""""

CoReCon 1.5 and later download the range-aware catalog from ``data-v2.zip``.
Earlier releases use the last scalar catalog at ``data.zip``. Upgrade to load
range constraints and receive new catalog updates.

To use datasets from the local installation, create an empty file named
``skip_update`` next to CoReCon's ``__init__.py`` and restart Python. CoReCon
then reads the local ``data`` directory. Remove the file to resume automatic
updates.

Known issues
""""""""""""

CoReCon hangs during import
---------------------------
Users using some internet providers have reported_ issues in connecting to github raw user contents, which is used by CoReCon to autonomously update available 
constraints when imported. For some users this results in the import statement hanging.

.. _reported: https://github.com/orgs/community/discussions/42655

Use the ``skip_update`` file described above to avoid the network check. You can
refresh the local catalog by downloading the `data directory`_ from the GitHub
repository and replacing your local copy.

.. _data directory: https://github.com/EGaraldi/corecon/tree/master/corecon/data

