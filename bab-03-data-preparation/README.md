# Praktikum Bab 3: Data Preparation (Missing Values, Outlier & Imbalanced Data)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 3: Data Preparation (Missing Values, Outlier & Imbalanced Data)** pada mata kuliah Machine Learning.

- **Dataset:** Dataset sintetis (`make_classification`, 2.000 sampel, 10 fitur, rasio kelas 95/5, 5% *missing values*, dan 20 *outlier* ekstrem pada `fitur_1`)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, Imbalanced-learn

## Tujuan Praktikum
1. Melakukan eksplorasi awal (*missing values*, distribusi kelas tidak seimbang 95/5, dan statistik deskriptif).
2. Membandingkan metode imputasi **Mean Imputation** vs **KNN Imputer** terhadap performa kelas minoritas.
3. Mendeteksi *outlier* menggunakan metode **IQR (Interquartile Range)** dan **IsolationForest**.
4. Membandingkan 4 strategi penanganan *imbalanced data*: *Baseline*, `class_weight='balanced'`, *Random Undersampling*, dan **SMOTE** di dalam `ImbPipeline`.
5. Menguji sensitivitas parameter `k_neighbors` pada **SMOTE**.

## Isi File
- `praktikum-bab-03-data-preparation.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-03-data-preparation.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Instalasi dan import pustaka (`imbalanced-learn`, `scikit-learn`, dll.).
- Pembangkitan dataset sintetis dengan *missing values* dan *outlier*.
- Visualisasi distribusi kelas dan jumlah *missing values* per kolom.
- Perbandingan imputasi Mean vs Median vs `KNNImputer(n_neighbors=5)`.
- Deteksi *outlier* menggunakan IQR dan `IsolationForest`.
- Perbandingan 4 strategi *imbalanced data* lengkap dengan Confusion Matrix dan kurva `k_neighbors` SMOTE.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-03-data-preparation.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
