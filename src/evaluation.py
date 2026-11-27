import numpy as np
from sklearn.metrics import (
    average_precision_score,
    roc_auc_score,
    brier_score_loss,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)


def expected_calibration_error(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 10) -> float:
    """
    Menghitung Expected Calibration Error (ECE) dengan binning seragam.
    ECE = sum_{b=1}^B (N_b / N) * |acc(b) - conf(b)|
    """
    bin_limits = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    n = len(y_true)

    for i in range(n_bins):
        low, high = bin_limits[i], bin_limits[i + 1]
        mask = (y_prob >= low) & (y_prob < high) if i < n_bins - 1 else (y_prob >= low) & (y_prob <= high)
        n_b = np.sum(mask)

        if n_b > 0:
            acc_b = np.mean(y_true[mask])
            conf_b = np.mean(y_prob[mask])
            ece += (n_b / n) * np.abs(acc_b - conf_b)

    return float(ece)


def precision_recall_at_k(y_true: np.ndarray, y_prob: np.ndarray, k_fraction: float = 0.10, seed: int = 42):
    """
    Menghitung Precision@k% dan Recall@k% untuk skenario kapasitas intervensi terbatas (kuota top-k%).
    Menyertakan penanganan nilai kembar (tie-breaking deterministik) untuk kasus Isotonic Regression.
    """
    n = len(y_true)
    k = max(1, int(np.floor(n * k_fraction)))

    # Tie-breaking deterministik menggunakan penambahan jitter sangat kecil jika terdapat nilai kembar
    rng = np.random.RandomState(seed)
    jitter = rng.uniform(-1e-9, 1e-9, size=n)
    adjusted_scores = y_prob + jitter
    top_k_idx = np.argsort(adjusted_scores)[::-1][:k]

    tp_at_k = y_true[top_k_idx].sum()
    total_positives = y_true.sum()

    prec_at_k = tp_at_k / k
    rec_at_k = tp_at_k / total_positives if total_positives > 0 else 0.0
    return float(prec_at_k), float(rec_at_k)


def evaluate_predictions(
    model_name: str,
    split_name: str,
    y_true: np.ndarray,
    y_prob: np.ndarray,
    threshold: float = 0.50,
    k_fraction: float = 0.10,
) -> dict:
    """
    Menghitung dictionary lengkap seluruh metrik evaluasi proyek P5:
    - PR-AUC & ROC-AUC (kinerja pemeringkatan diskriminatif)
    - Brier score & ECE (reliabilitas kalibrasi probabilitas)
    - Precision@10% & Recall@10% (kapasitas intervensi klinis terbatas)
    - Precision, Recall, F1, Flagged Rate pada threshold spesifik
    - Matriks kebingungan (TP, FP, TN, FN)
    - Base rate data aktual (sebagai perbandingan random baseline)
    """
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()
    prec_k, rec_k = precision_recall_at_k(y_true, y_prob, k_fraction=k_fraction)
    base_rate = float(np.mean(y_true))
    flagged_rate = float(np.mean(y_pred))
    ece = expected_calibration_error(y_true, y_prob, n_bins=10)

    return {
        "model": model_name,
        "split": split_name,
        "threshold": round(threshold, 4),
        "base_rate": round(base_rate, 4),
        "flagged_rate": round(flagged_rate, 4),
        "brier_score": round(float(brier_score_loss(y_true, y_prob)), 4),
        "ece": round(ece, 4),
        "pr_auc": round(float(average_precision_score(y_true, y_prob)), 4),
        "roc_auc": round(float(roc_auc_score(y_true, y_prob)), 4),
        "precision_at_10pct": round(prec_k, 4),
        "recall_at_10pct": round(rec_k, 4),
        "precision_thr": round(float(precision_score(y_true, y_pred, zero_division=0)), 4),
        "recall_thr": round(float(recall_score(y_true, y_pred, zero_division=0)), 4),
        "f1_thr": round(float(f1_score(y_true, y_pred, zero_division=0)), 4),
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn),
    }
