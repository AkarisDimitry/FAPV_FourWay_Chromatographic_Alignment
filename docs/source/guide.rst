User guide
==========

Installation
------------

.. code-block:: bash

   git clone https://github.com/AkarisDimitry/FAPV_FourWay_Chromatographic_Alignment.git
   cd FAPV_FourWay_Chromatographic_Alignment
   pip install .

The package installs the validated Chemometrics implementation at a specific source revision. Git is required to fetch that dependency.

Quickstart
----------

.. code-block:: python

   from fapv import FAPV, generate_chromatograms

   data = generate_chromatograms(interferents=1)
   model = FAPV(n_analytes=data.analytes, remove_interferents=True)
   model.fit(data.tensor[:data.calibration_count], data.spectra, data.retention_time)
   result = model.transform(data.tensor)

The input tensor order is (samples, excitation, emission, retention) for four-way LC-FS data, or (samples, spectral, retention) for three-way data. Pure spectral vectors are supplied as component-by-channel matrices. The reference chromatographic profiles are estimated from calibration data only.

Research and provenance
-----------------------

The research underlying FAPV is described in `Lombardi & Bortolato (2018) <https://doi.org/10.1016/j.microc.2018.06.041>`_ and `Alcaraz et al. (2025) <https://doi.org/10.1016/j.aca.2025.344044>`_. Both original repositories now share one maintained implementation in `Chemometrics <https://github.com/AkarisDimitry/Chemometrics>`_.
