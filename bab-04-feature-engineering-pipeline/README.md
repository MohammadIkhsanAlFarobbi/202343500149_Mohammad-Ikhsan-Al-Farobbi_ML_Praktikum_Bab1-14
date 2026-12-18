# Praktikum Bab 4: Feature Engineering, Feature Selection & Pipeline

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 4: Feature Engineering, Feature Selection & Pipeline** pada mata kuliah Machine Learning.

- **Dataset:** Titanic (`seaborn.load_dataset('titanic')`) & Breast Cancer Wisconsin (`load_breast_cancer`)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Melakukan eksplorasi data dan membuat fitur baru (*feature engineering*) pada dataset Titanic.
2. Membangun *preprocessing pipeline* yang bebas *data leakage* menggunakan `ColumnTransformer` dan `Pipeline`.
3. Membandingkan teknik *feature selection*: **Filter** (`SelectKBest`), **Wrapper** (`RFE`), dan **Embedded** (importance/L1).
4. Menganalisis pengaruh jumlah fitur terpilih (`k`) terhadap performa model pada dataset Breast Cancer.

## Isi File
- `praktikum-bab-04-feature-engineering-pipeline.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-04-feature-engineering-pipeline.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Import pustaka dan EDA dataset Titanic.
- Pembuatan fitur turunan dan pemisahan fitur numerik vs kategorikal.
- Implementasi `ColumnTransformer` + `Pipeline` dan visualisasi koefisien model.
- Perbandingan *feature selection* Filter, Wrapper, dan Embedded pada dataset Breast Cancer.
- Analisis kurva akurasi/F1 terhadap jumlah fitur `k` pada `SelectKBest`.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-04-feature-engineering-pipeline.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
