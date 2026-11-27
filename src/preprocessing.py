import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def audit_and_clean_data(csv_path: str) -> pd.DataFrame:
    """
    Membaca CSV Kaggle, mencetak laporan audit data, dan membersihkan anomali.
    
    Langkah:
    1. Membaca dataset mentah dan mengecek missing values serta duplikasi.
    2. Parsing tanggal ScheduledDay dan AppointmentDay ke format UTC datetime.
    3. Menghitung lead_time_days = (AppointmentDay - ScheduledDay) pada level hari.
    4. Membersihkan anomali domain: Age >= 0 dan lead_time_days >= 0.
    5. Mengekstraksi fitur waktu bebas-kebocoran: scheduled_hour, scheduled_dayofweek, 
       appointment_dayofweek, same_day_appointment.
    6. Melakukan mapping label target biner: 'Yes' (No-show) -> 1, 'No' (Hadir) -> 0.
    7. Mengurutkan data secara kronologis berdasarkan waktu janji temu dan pendaftaran.
    """
    df = pd.read_csv(csv_path)
    print("=== AUDIT AWAL DATASET KAGGLE ===")
    print(f"Jumlah baris awal : {len(df):,}")
    print(f"Jumlah kolom      : {df.shape[1]}")
    missing_counts = df.isnull().sum()
    print(f"Missing values    :\n{missing_counts[missing_counts > 0] if (missing_counts > 0).any() else 'Tidak ada missing values'}")
    print(f"Baris duplikat    : {df.duplicated().sum()}")

    # Parse datetime
    df["ScheduledDay"] = pd.to_datetime(df["ScheduledDay"], utc=True)
    df["AppointmentDay"] = pd.to_datetime(df["AppointmentDay"], utc=True)

    # Normalisasi tanggal ke level hari untuk menghitung lead_time_days
    sched_date = df["ScheduledDay"].dt.normalize()
    appt_date = df["AppointmentDay"].dt.normalize()
    df["lead_time_days"] = (appt_date - sched_date).dt.days

    # Audit anomali nilai
    invalid_age = (df["Age"] < 0).sum()
    negative_lead = (df["lead_time_days"] < 0).sum()
    print(f"Anomali Age < 0   : {invalid_age}")
    print(f"Anomali lead < 0  : {negative_lead}")

    # Bersihkan anomali yang tidak valid secara domain
    df = df[(df["Age"] >= 0) & (df["lead_time_days"] >= 0)].copy()

    # Ekstraksi fitur temporal (tanpa kebocoran / data leakage)
    df["scheduled_hour"] = df["ScheduledDay"].dt.hour
    df["scheduled_dayofweek"] = df["ScheduledDay"].dt.dayofweek
    df["appointment_dayofweek"] = df["AppointmentDay"].dt.dayofweek
    df["same_day_appointment"] = (df["lead_time_days"] == 0).astype(int)

    # Mapping target biner: 'Yes' (No-show) -> 1, 'No' (Hadir) -> 0
    df["target"] = df["No-show"].map({"Yes": 1, "No": 0})

    # Urutkan secara kronologis (mencegah temporal leakage)
    df = df.sort_values(by=["AppointmentDay", "ScheduledDay", "AppointmentID"]).reset_index(drop=True)

    print("\n=== SETELAH PEMBERSIHAN ANOMALI ===")
    print(f"Jumlah baris bersih: {len(df):,}")
    print(f"Distribusi target (0=Hadir, 1=No-show):\n{df['target'].value_counts(normalize=True).round(4)}")
    return df


def chronological_split(df: pd.DataFrame, train_ratio: float = 0.70, val_ratio: float = 0.15):
    """
    Membagi data secara kronologis (70% Train, 15% Validation/Calibration, 15% Test).
    Mencegah temporal leakage dibandingkan random train-test split.
    """
    n = len(df)
    train_end = int(n * train_ratio)
    val_end = int(n * (train_ratio + val_ratio))

    train_df = df.iloc[:train_end].copy()
    val_df = df.iloc[train_end:val_end].copy()
    test_df = df.iloc[val_end:].copy()

    feature_cols_num = [
        "Age", "lead_time_days", "scheduled_hour",
        "scheduled_dayofweek", "appointment_dayofweek", "same_day_appointment",
        "Scholarship", "Hipertension", "Diabetes", "Alcoholism", "Handcap", "SMS_received"
    ]
    feature_cols_cat = ["Gender", "Neighbourhood"]

    X_train = train_df[feature_cols_num + feature_cols_cat]
    y_train = train_df["target"].values

    X_val = val_df[feature_cols_num + feature_cols_cat]
    y_val = val_df["target"].values

    X_test = test_df[feature_cols_num + feature_cols_cat]
    y_test = test_df["target"].values

    print("\n=== RINGKASAN CHRONOLOGICAL SPLIT ===")
    print(f"Train : {len(X_train):,} baris | No-show rate: {y_train.mean():.4f} | Periode: {train_df['AppointmentDay'].min().date()} s.d. {train_df['AppointmentDay'].max().date()}")
    print(f"Val   : {len(X_val):,} baris | No-show rate: {y_val.mean():.4f} | Periode: {val_df['AppointmentDay'].min().date()} s.d. {val_df['AppointmentDay'].max().date()}")
    print(f"Test  : {len(X_test):,} baris | No-show rate: {y_test.mean():.4f} | Periode: {test_df['AppointmentDay'].min().date()} s.d. {test_df['AppointmentDay'].max().date()}")

    return (X_train, y_train), (X_val, y_val), (X_test, y_test), feature_cols_num, feature_cols_cat


def build_preprocessor(num_cols: list, cat_cols: list) -> ColumnTransformer:
    """
    Membangun pipeline ColumnTransformer.
    StandardScaler untuk fitur numerik, OneHotEncoder untuk fitur kategorik.
    Preprocessor di-fit eksklusif pada Training set untuk mencegah information leakage.
    """
    return ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols),
        ]
    )
