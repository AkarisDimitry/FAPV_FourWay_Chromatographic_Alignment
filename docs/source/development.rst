Development
===========

Repository integration
----------------------

The original FAPV Python source was identical to the corresponding files in Chemometrics. Both histories have been merged into the canonical repository, including the original FAPV commit 040b059. This entry-point package depends on source revision a9d86bb and delegates all calculations to the maintained package.

.. code-block:: bash

   pip install '.[docs]'
   python -m unittest discover -s tests -v
   sphinx-build -W -b html docs/source docs/_build/html

The integration tests verify canonical class identity, four-way area preservation, interferent removal and compatibility with the original FAPV32 interface.
