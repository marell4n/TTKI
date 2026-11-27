import numpy as np
from sklearn.calibration import _SigmoidCalibration
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import f1_score


class PostHocCalibrator:
    """
    Wrapper kalibrasi pasca-pelatihan (post-hoc) untuk model yang sudah di-fit (prefit).
    Mendukung metode Platt Scaling (Sigmoid) dan Isotonic Regression.
    """
    def __init__(self, base_estimator, method: str = "sigmoid"):
        self.base_estimator = base_estimator
        self.method = method
        if method == "sigmoid":
            self.calibrator = _SigmoidCalibration()
        elif method == "isotonic":
            self.calibrator = IsotonicRegression(out_of_bounds="clip")
        else:
            raise ValueError(f"Metode kalibrasi '{method}' tidak didukung.")

    def fit(self, X_val, y_val):
        y_prob = self.base_estimator.predict_proba(X_val)[:, 1]
        self.calibrator.fit(y_prob, y_val)
        return self

    def predict_proba(self, X) -> np.ndarray:
        y_prob = self.base_estimator.predict_proba(X)[:, 1]
        cal_prob = self.calibrator.predict(y_prob)
        cal_prob = np.clip(cal_prob, 0.0, 1.0)
        return np.column_stack([1.0 - cal_prob, cal_prob])


def find_optimal_threshold(y_val: np.ndarray, y_val_prob: np.ndarray, metric: str = "f1") -> float:
    """
    Mencari ambang keputusan (threshold) unconstrained pada Validation set untuk memaksimalkan metrik (F1).
    Biasanya menghasilkan threshold rendah (misal ~0.20-0.25) yang menandai 45-53% pasien.
    """
    thresholds = np.linspace(0.05, 0.95, 91)
    best_score = -1.0
    best_thr = 0.50

    for thr in thresholds:
        y_pred = (y_val_prob >= thr).astype(int)
        if metric == "f1":
            score = f1_score(y_val, y_pred, zero_division=0)
        else:
            raise ValueError(f"Metrik '{metric}' belum didukung.")

        if score > best_score:
            best_score = score
            best_thr = thr

    print(f"Optimal threshold ({metric}) pada Validation: {best_thr:.2f} (Skor: {best_score:.4f})")
    return float(best_thr)


def find_capacity_threshold(y_val_prob: np.ndarray, capacity_fraction: float = 0.10) -> float:
    """
    Mencari ambang keputusan berbasis batas kapasitas staf klinik (misal kuota 10%).
    Mengambil nilai persentil ke-(1 - capacity_fraction), yaitu persentil ke-90.
    Setiap pasien dengan skor di atas ambang ini mencakup tepat 10% populasi teratas.
    """
    percentile = (1.0 - capacity_fraction) * 100.0
    capacity_thr = float(np.percentile(y_val_prob, percentile))
    print(f"Capacity-based threshold (top {int(capacity_fraction*100)}%) pada Validation: {capacity_thr:.4f}")
    return capacity_thr


def fit_calibrators(pipeline, X_val, y_val) -> dict:
    """
    Melakukan post-hoc probability calibration (Platt Scaling dan Isotonic Regression)
    menggunakan Validation set sebagai calibration set.
    """
    # Platt scaling (metode sigmoid - parametrik, monotonik ketat)
    cal_sigmoid = PostHocCalibrator(pipeline, method="sigmoid").fit(X_val, y_val)

    # Isotonic regression (metode non-parametrik bertangga)
    cal_isotonic = PostHocCalibrator(pipeline, method="isotonic").fit(X_val, y_val)

    return {"Sigmoid_Platt": cal_sigmoid, "Isotonic": cal_isotonic}
