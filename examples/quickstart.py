"""Four-way FAPV alignment through the unified implementation."""

from fapv import Calibration, FAPV, generate_chromatograms, rmse


def main():
    data = generate_chromatograms(interferents=1)
    n = data.calibration_count
    model = FAPV(n_analytes=data.analytes, remove_interferents=True)
    model.fit(data.tensor[:n], data.spectra, data.retention_time)
    result = model.transform(data.tensor)
    areas = result.areas[:, : data.analytes]
    target = data.concentrations[:, : data.analytes]
    predicted = Calibration().fit(areas[:n], target[:n]).predict(areas[n:])
    print("Held-out RMSE:", rmse(target[n:], predicted))


if __name__ == "__main__":
    main()
