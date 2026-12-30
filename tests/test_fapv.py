import unittest

import numpy as np

import chemometrics
from fapv import FAPV, FAPV32, generate_chromatograms


class FAPVIntegrationTests(unittest.TestCase):
    def test_uses_canonical_implementation(self):
        self.assertIs(FAPV, chemometrics.FAPV)

    def test_four_way_alignment(self):
        data = generate_chromatograms(
            samples=12,
            analytes=2,
            interferents=1,
            spectral_sizes=(12, 10),
            time_points=80,
            calibration_count=8,
            noise=0,
        )
        model = FAPV(n_analytes=2, remove_interferents=True, area_mode="integral").fit(
            data.tensor[:8], data.spectra, data.retention_time
        )
        result = model.transform(data.tensor[8:])
        np.testing.assert_allclose(result.areas, data.concentrations[8:], atol=1e-9)
        np.testing.assert_array_equal(result.aligned_profiles[:, 2], 0)

    def test_legacy_interface(self):
        data = generate_chromatograms(
            samples=10,
            analytes=2,
            spectral_sizes=(12, 10),
            time_points=80,
            calibration_count=6,
            noise=0,
        )
        legacy = FAPV32()
        legacy.import_data_dict(
            {"D": data.tensor, "S": list(data.spectra), "Nc": 6, "Na": 2, "Ni": 0}
        )
        aligned, _, _ = legacy.aling(area="sum")
        self.assertEqual(aligned.shape, data.tensor.shape)


if __name__ == "__main__":
    unittest.main()
