import os
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from src.preprocessing import audit_and_clean_data, chronological_split, build_preprocessor
from src.evaluation import evaluate_predictions

SEED = 42
DATA_PATH = "data/KaggleV2-May-2016.csv"
OUTPUT_PATH = "results/baseline_metrics.csv"


def main():
    os.makedirs("results", exist_ok=True)
    os.makedirs("figures", exist_ok=True)

    if not os.path.exists(DATA_PATH):
        print(f"Error: Dataset tidak ditemukan di '{DATA_PATH}'.")
        print("Silakan unduh file KaggleV2-May-2016.csv dari Kaggle dan letakkan di dalam folder 'data/'.")
        print("Tautan: https://www.kaggle.com/datasets/joniarroba/noshowappointments")
        return

    df = audit_and_clean_data(DATA_PATH)
    (X_train, y_train), (X_val, y_val), (X_test, y_test), num_cols, cat_cols = chronological_split(df)

    models = {
        "Baseline_LogisticRegression": LogisticRegression(max_iter=1000, random_state=SEED),
        "Baseline_RandomForest": RandomForestClassifier(
            n_estimators=200,
            max_depth=12,
            min_samples_leaf=5,
            n_jobs=-1,
            random_state=SEED,
        ),
    }

    records = []
    print("\nMelatih model baseline...")
    for name, clf in models.items():
        print(f"-> Fitting {name} pada Train set...")
        pipe = Pipeline([
            ("prep", build_preprocessor(num_cols, cat_cols)),
            ("clf", clf),
        ])
        pipe.fit(X_train, y_train)

        for split_name, X_s, y_s in [("Validation", X_val, y_val), ("Test", X_test, y_test)]:
            y_prob = pipe.predict_proba(X_s)[:, 1]
            metrics = evaluate_predictions(
                model_name=name,
                split_name=split_name,
                y_true=y_s,
                y_prob=y_prob,
                threshold=0.50,
                k_fraction=0.10,
            )
            records.append(metrics)

    results_df = pd.DataFrame(records)
    results_df.to_csv(OUTPUT_PATH, index=False)

    print("\n=== HASIL BASELINE MINGGU 2 (THRESHOLD = 0.50) ===")
    print(results_df.to_string(index=False))
    print(f"\nLog metrik tersimpan di: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
