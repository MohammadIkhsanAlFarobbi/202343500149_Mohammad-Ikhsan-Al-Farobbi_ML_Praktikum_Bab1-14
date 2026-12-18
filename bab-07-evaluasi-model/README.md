# Praktikum Bab 7: Evaluasi Model Klasifikasi & Validasi Silang

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 7: Evaluasi Model Klasifikasi & Validasi Silang** pada mata kuliah Machine Learning.

- **Dataset:** Breast Cancer Wisconsin (`load_breast_cancer`, 569 sampel, 30 fitur)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Memahami keterbatasan metrik *Accuracy* dan menginterpretasikan Confusion Matrix (TP, TN, FP, FN).
2. Membandingkan **Logistic Regression**, **Decision Tree**, **KNN**, dan **Random Forest** dengan ROC-AUC dan PR-AUC.
3. Menganalisis pengaruh perubahan *decision threshold* (`0.1`–`0.9`) terhadap Precision, Recall, dan F1-Score.
4. Menerapkan **Stratified 5-Fold dan 10-Fold Cross-Validation** untuk mengukur stabilitas model.

## Isi File
- `praktikum-bab-07-evaluasi-model.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-07-evaluasi-model.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Import pustaka, pemuatan dataset, dan pelatihan 4 model klasifikasi.
- Tabel perbandingan metrik dan visualisasi 4 Confusion Matrix.
- Plot kurva ROC-AUC dan kurva Precision-Recall.
- Analisis *threshold trade-off* pada Logistic Regression.
- Evaluasi stabilitas model dengan Stratified 5-Fold & 10-Fold Cross-Validation.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-07-evaluasi-model.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
