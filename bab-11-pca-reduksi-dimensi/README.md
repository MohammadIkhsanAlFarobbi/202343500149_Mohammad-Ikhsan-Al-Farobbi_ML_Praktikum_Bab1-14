# Praktikum Bab 11: PCA & Reduksi Dimensi (PCA, t-SNE, LDA)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 11: PCA & Reduksi Dimensi (PCA, t-SNE, LDA)** pada mata kuliah Machine Learning.

- **Dataset:** Wine (`load_wine`) & Breast Cancer Wisconsin (`load_breast_cancer`)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Memahami konsep *explained variance ratio* pada **PCA (Principal Component Analysis)**.
2. Membandingkan visualisasi reduksi dimensi 2D menggunakan **PCA**, **t-SNE**, dan **LDA**.
3. Menguji dampak reduksi dimensi PCA terhadap performa klasifikasi **KNN**.

## Isi File
- `praktikum-bab-11-pca-reduksi-dimensi.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-11-pca-reduksi-dimensi.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Normalisasi fitur dengan `StandardScaler` sebelum reduksi dimensi.
- Plot *cumulative explained variance* PCA.
- Visualisasi proyeksi 2D PCA, t-SNE, dan LDA.
- Perbandingan akurasi KNN sebelum dan sesudah PCA.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-11-pca-reduksi-dimensi.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
