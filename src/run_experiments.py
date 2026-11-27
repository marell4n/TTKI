import os
import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from src.preprocessing import audit_and_clean_data, chronological_split, build_preprocessor
from src.evaluation import evaluate_predictions
from src.calibration import find_optimal_threshold, find_capacity_threshold, fit_calibrators

SEED = 42
DATA_PATH = "data/KaggleV2-May-2016.csv"
OUTPUT_PATH = "results/metrics.csv"


def main():
    os.makedirs("results", exist_ok=True)
    os.makedirs("figures", exist_ok=True)

    if not os.path.exists(DATA_PATH):
        print(f"Error: Dataset tidak ditemukan di '{DATA_PATH}'.")
        print("Silakan unduh file KaggleV2-May-2016.csv dari Kaggle dan letakkan di dalam folder 'data/'.")
        return

    df = audit_and_clean_data(DATA_PATH)
    (X_train, y_train), (X_val, y_val), (X_test, y_test), num_cols, cat_cols = chronological_split(df)

    # Catat Random Baseline pada Test set
    test_base_rate = float(np.mean(y_test))
    print(f"\n[INFO] Test set base rate aktual (No-show): {test_base_rate:.4f} ({y_test.sum():,} dari {len(y_test):,} janji temu)")
    print(f"[INFO] Batas teoretis maksimal Recall@10%: {int(len(y_test)*0.10) / y_test.sum():.4f}")

    base_models = {
        "LogisticRegression": LogisticRegression(max_iter=1000, random_state=SEED),
        "RandomForest": RandomForestClassifier(
            n_estimators=200,
            max_depth=12,
            min_samples_leaf=5,
            n_jobs=-1,
            random_state=SEED,
        ),
    }

    records = []

    # 0. Benchmark: Random Baseline
    records.append({
        "model": "Random_Baseline",
        "split": "Test",
        "threshold": 0.5000,
        "base_rate": round(test_base_rate, 4),
        "flagged_rate": 0.1000,
        "brier_score": round(test_base_rate * (1 - test_base_rate), 4),
        "ece": round(abs(test_base_rate - 0.5), 4),
        "pr_auc": round(test_base_rate, 4),
        "roc_auc": 0.5000,
        "precision_at_10pct": round(test_base_rate, 4),
        "recall_at_10pct": 0.1000,
        "precision_thr": round(test_base_rate, 4),
        "recall_thr": 0.1000,
        "f1_thr": round(2 * test_base_rate * 0.10 / (test_base_rate + 0.10), 4),
        "tp": int(round(test_base_rate * len(y_test) * 0.10)),
        "fp": int(round((1 - test_base_rate) * len(y_test) * 0.10)),
        "tn": int(round((1 - test_base_rate) * len(y_test) * 0.90)),
        "fn": int(round(test_base_rate * len(y_test) * 0.90)),
    })

    for model_name, clf in base_models.items():
        print(f"\n==========================================")
        print(f"Eksperimen untuk model: {model_name}")
        print(f"==========================================")

        pipe = Pipeline([
            ("prep", build_preprocessor(num_cols, cat_cols)),
            ("clf", clf),
        ])
        pipe.fit(X_train, y_train)

        y_prob_val = pipe.predict_proba(X_val)[:, 1]
        y_prob_test = pipe.predict_proba(X_test)[:, 1]

        # 1. Baseline uncalibrated (threshold 0.50)
        rec_base_test = evaluate_predictions(f"{model_name}_Uncalibrated", "Test", y_test, y_prob_test, threshold=0.50)
        records.append(rec_base_test)

        # 2. Skenario A1: F1-Tuned Threshold (Unconstrained - menunjukkan trade-off & over-flagging)
        opt_f1_thr = find_optimal_threshold(y_val, y_prob_val, metric="f1")
        rec_f1_test = evaluate_predictions(f"{model_name}_F1TunedThr", "Test", y_test, y_prob_test, threshold=opt_f1_thr)
        records.append(rec_f1_test)

        # 3. Skenario A2: Capacity-based Threshold (90th percentile - selaras kuota 10% klinik)
        cap_thr = find_capacity_threshold(y_prob_val, capacity_fraction=0.10)
        rec_cap_test = evaluate_predictions(f"{model_name}_CapacityThr10pct", "Test", y_test, y_prob_test, threshold=cap_thr)
        records.append(rec_cap_test)

        # 4. Skenario B: Post-hoc Calibration (Platt Scaling vs Isotonic)
        calibrators = fit_calibrators(pipe, X_val, y_val)
        for cal_name, cal_model in calibrators.items():
            y_prob_test_cal = cal_model.predict_proba(X_test)[:, 1]
            rec_cal = evaluate_predictions(f"{model_name}_{cal_name}", "Test", y_test, y_prob_test_cal, threshold=0.50)
            records.append(rec_cal)

    results_df = pd.DataFrame(records)
    results_df.to_csv(OUTPUT_PATH, index=False)
    print("\n=== HASIL LENGKAP EKSPERIMEN ===")
    display_cols = ["model", "threshold", "flagged_rate", "brier_score", "ece", "pr_auc", "precision_at_10pct", "recall_at_10pct", "f1_thr"]
    print(results_df[display_cols].to_string(index=False))
    print(f"\nSemua metrik tersimpan di: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
