import json
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.svm import SVC

BASE_DIR = Path(__file__).resolve().parent
NUM_COLS = ["age", "trestbps", "chol", "thalach", "oldpeak"]
CAT_COLS = ["sex", "cp", "fbs", "restecg", "exang", "slope", "ca", "thal"]
FEATURE_COLS = NUM_COLS + CAT_COLS

st.set_page_config(
    page_title="Prediksi Risiko Penyakit Jantung",
    page_icon="❤️",
    layout="centered",
)

st.title("❤️ Prediksi Risiko Penyakit Jantung")
st.caption("Mini Project End-to-End Praktikum Machine Learning — Bab 14 | Mohammad Ikhsan Al Farobbi | NPM: 202343500149 | Kelas: R7B")

st.info(
    "**Disclaimer:** Aplikasi ini dibuat untuk keperluan **edukasi dan praktikum** menggunakan dataset "
    "Heart Disease UCI Cleveland. Hasil prediksi **bukan merupakan diagnosis medis**."
)


def train_fallback_model():
    csv_candidates = [BASE_DIR / "data" / "heart.csv", BASE_DIR / "heart.csv"]
    csv_path = next((p for p in csv_candidates if p.exists()), None)
    if csv_path is None:
        raise FileNotFoundError("File `data/heart.csv` tidak ditemukan di repository.")

    df = pd.read_csv(csv_path)
    X = df[FEATURE_COLS].copy()
    y = df["target"].copy()

    preprocessor = ColumnTransformer([
        ("num", Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]), NUM_COLS),
        ("cat", Pipeline([
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]), CAT_COLS),
    ])
    model = Pipeline([
        ("prep", preprocessor),
        ("clf", SVC(kernel="rbf", C=1.0, probability=True, random_state=42)),
    ])
    model.fit(X, y)

    defaults = {c: round(float(X[c].median()), 2) for c in NUM_COLS}
    for c in CAT_COLS:
        defaults[c] = float(X[c].mode().iloc[0])
    return model, FEATURE_COLS, defaults


@st.cache_resource
def load_artifacts():
    try:
        model = joblib.load(BASE_DIR / "model_heart.pkl")
        fitur = joblib.load(BASE_DIR / "fitur_heart.pkl")
        with open(BASE_DIR / "fitur_default.json", "r", encoding="utf-8") as f:
            defaults = json.load(f)
        return model, fitur, defaults
    except Exception:
        return train_fallback_model()


model, fitur_cols, defaults = load_artifacts()

with st.form("form_prediksi"):
    st.subheader("Masukkan Data Klinis Pasien")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Usia (tahun)", min_value=18, max_value=100, value=int(defaults.get("age", 54)))
        sex = st.selectbox("Jenis Kelamin", options=[1, 0], format_func=lambda x: "Laki-laki (1)" if x == 1 else "Perempuan (0)")
        cp = st.selectbox(
            "Tipe Nyeri Dada (cp)",
            options=[1, 2, 3, 4],
            format_func=lambda x: {
                1: "1 — Typical Angina",
                2: "2 — Atypical Angina",
                3: "3 — Non-anginal Pain",
                4: "4 — Asymptomatic",
            }[x],
        )
        trestbps = st.number_input("Tekanan Darah Istirahat (mmHg)", min_value=80, max_value=220, value=int(defaults.get("trestbps", 130)))
        chol = st.number_input("Kolesterol Serum (mg/dl)", min_value=100, max_value=600, value=int(defaults.get("chol", 240)))
        fbs = st.selectbox("Gula Darah Puasa > 120 mg/dl (fbs)", options=[0, 1], format_func=lambda x: "Ya (1)" if x == 1 else "Tidak (0)")

    with col2:
        restecg = st.selectbox(
            "Hasil EKG Istirahat (restecg)",
            options=[0, 1, 2],
            format_func=lambda x: {0: "0 — Normal", 1: "1 — Kelainan Gelombang ST-T", 2: "2 — Hipertrofi Ventrikel Kiri"}[x],
        )
        thalach = st.number_input("Detak Jantung Maksimum (thalach)", min_value=60, max_value=220, value=int(defaults.get("thalach", 150)))
        exang = st.selectbox("Angina Saat Olahraga (exang)", options=[0, 1], format_func=lambda x: "Ya (1)" if x == 1 else "Tidak (0)")
        oldpeak = st.number_input("ST Depression (oldpeak)", min_value=0.0, max_value=7.0, value=float(defaults.get("oldpeak", 1.0)), step=0.1)
        slope = st.selectbox("Kemiringan ST (slope)", options=[1, 2, 3], format_func=lambda x: {1: "1 — Upsloping", 2: "2 — Flat", 3: "3 — Downsloping"}[x])
        ca = st.selectbox("Jumlah Pembuluh Besar Terlihat (ca)", options=[0, 1, 2, 3])
        thal = st.selectbox("Thalassemia (thal)", options=[3, 6, 7], format_func=lambda x: {3: "3 — Normal", 6: "6 — Fixed Defect", 7: "7 — Reversible Defect"}[x])

    submitted = st.form_submit_button("Prediksi Risiko", use_container_width=True)

if submitted:
    row = {
        "age": age, "sex": sex, "cp": cp, "trestbps": trestbps, "chol": chol,
        "fbs": fbs, "restecg": restecg, "thalach": thalach, "exang": exang,
        "oldpeak": oldpeak, "slope": slope, "ca": ca, "thal": thal,
    }
    X_in = pd.DataFrame([row])[fitur_cols]
    prob = float(model.predict_proba(X_in)[0, 1])
    pred = int(model.predict(X_in)[0])

    st.divider()
    st.subheader("Hasil Prediksi")
    st.progress(min(max(prob, 0.0), 1.0))
    if pred == 1:
        st.error(f"**Terindikasi Berisiko Penyakit Jantung** — Probabilitas Risiko: **{prob*100:.1f}%**")
        st.write("Saran: konsultasikan hasil pemeriksaan klinis lengkap dengan tenaga medis profesional.")
    else:
        st.success(f"**Risiko Rendah / Sehat** — Probabilitas Risiko: **{prob*100:.1f}%**")
        st.write("Tetap jaga pola makan, aktivitas fisik, dan pemeriksaan kesehatan rutin.")
