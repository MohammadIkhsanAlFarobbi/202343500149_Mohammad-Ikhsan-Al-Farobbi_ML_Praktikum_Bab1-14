# Praktikum Bab 6: K-Nearest Neighbors (KNN) & Naive Bayes

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 6: K-Nearest Neighbors (KNN) & Naive Bayes** pada mata kuliah Machine Learning.

- **Dataset:** Breast Cancer Wisconsin (`load_breast_cancer`) & dataset teks Spam vs Ham berbahasa Indonesia (inline, 30 pesan)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Membuktikan pengaruh `StandardScaler` terhadap algoritma berbasis jarak (KNN).
2. Menguji variasi nilai `k` (`1..25`), bobot tetangga (`uniform` vs `distance`), dan metrik jarak (`euclidean`, `manhattan`, `chebyshev`).
3. Membandingkan performa **KNN** dan **Gaussian Naive Bayes** pada data tabular medis.
4. Menerapkan **Multinomial Naive Bayes** dengan `CountVectorizer` dan `TfidfVectorizer` untuk klasifikasi teks Spam vs Ham.

## Isi File
- `praktikum-bab-06-knn-naive-bayes.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-06-knn-naive-bayes.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- EDA Breast Cancer dan perbandingan skala fitur (`mean radius` vs `mean area`).
- Evaluasi KNN sebelum dan sesudah `StandardScaler`.
- Tuning `k`, perbandingan bobot, dan perbandingan metrik jarak.
- Perbandingan KNN terbaik vs GaussianNB lengkap dengan Confusion Matrix.
- Klasifikasi teks Spam vs Ham beserta visualisasi 10 kata indikator terkuat.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-06-knn-naive-bayes.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
