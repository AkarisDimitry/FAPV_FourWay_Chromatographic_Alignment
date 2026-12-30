# Functional Alignment of Pure Vectors (FAPV)

[![Tests](https://github.com/AkarisDimitry/FAPV_FourWay_Chromatographic_Alignment/actions/workflows/tests.yml/badge.svg)](https://github.com/AkarisDimitry/FAPV_FourWay_Chromatographic_Alignment/actions/workflows/tests.yml)
[![Documentation](https://github.com/AkarisDimitry/FAPV_FourWay_Chromatographic_Alignment/actions/workflows/pages.yml/badge.svg)](https://akarisdimitry.github.io/FAPV_FourWay_Chromatographic_Alignment/)

**FAPV is now part of the unified [Chemometrics](https://github.com/AkarisDimitry/Chemometrics) project.**
This repository remains an installable FAPV entry point, with a dependency on
the canonical and tested implementation. Both original histories have been
merged into Chemometrics.

![Animated FAPV alignment](examples/results/fapv_alignment.gif)

Functional Alignment of Pure Vectors aligns three- and four-way
chromatographic data affected by retention shifts, peak warping and spectral
overlap. A functional dictionary estimates pure elution profiles and rebuilds
the desired analytes using calibration-only reference shapes.

## Install

```bash
git clone https://github.com/AkarisDimitry/FAPV_FourWay_Chromatographic_Alignment.git
cd FAPV_FourWay_Chromatographic_Alignment
pip install .
```

Python 3.10+ and Git are required. Installation retrieves the pinned unified
Chemometrics source revision.

## Quickstart

```python
from fapv import FAPV, generate_chromatograms

data = generate_chromatograms(interferents=1)
model = FAPV(n_analytes=data.analytes, remove_interferents=True)
model.fit(data.tensor[:data.calibration_count], data.spectra, data.retention_time)
result = model.transform(data.tensor)
print(result.aligned.shape)
```

The historical `FAPV21` and `FAPV32` interfaces remain available through
`fapv` and `alig`.

## Gallery

![Four-way alignment and quantitative calibration](examples/results/fapv_dashboard.png)

Run the included quickstart with `python examples/quickstart.py`. The figures
come from the [canonical gallery script](https://github.com/AkarisDimitry/Chemometrics/blob/master/examples/fapv_gallery.py).
The experiment uses synthetic spectral signatures and a held-out test set.

[Full Chemometrics documentation](https://akarisdimitry.github.io/Chemometrics/) ·
[FAPV documentation](https://akarisdimitry.github.io/FAPV_FourWay_Chromatographic_Alignment/)

## Publications

- J. M. Lombardi and S. A. Bortolato, *Microchemical Journal* 142 (2018), 219–228.
  [DOI 10.1016/j.microc.2018.06.041](https://doi.org/10.1016/j.microc.2018.06.041).
- M. R. Alcaraz, M. Montemurro, P. L. Pisano, J. M. Lombardi and S. A. Bortolato,
  *Analytica Chimica Acta* 1356 (2025), 344044.
  [DOI 10.1016/j.aca.2025.344044](https://doi.org/10.1016/j.aca.2025.344044).

Licensed under the [MIT License](LICENSE), as declared by the original FAPV project.
