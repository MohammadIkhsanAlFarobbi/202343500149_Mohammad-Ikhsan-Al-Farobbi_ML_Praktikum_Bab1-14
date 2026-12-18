# Praktikum Bab 1: Konsep Dasar Machine Learning (Klasifikasi Iris & KNN)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi, kode, dan laporan praktikum **Bab 1: Konsep Dasar Machine Learning** menggunakan algoritma **K-Nearest Neighbors (KNN)** pada dataset Iris.

- **Dataset:** Iris (`load_iris`, 150 sampel, 4 fitur numerik, 3 kelas seimbang 50/50/50, 0 *missing values*)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Memahami alur dasar *supervised learning* untuk masalah klasifikasi.
2. Melakukan eksplorasi data (EDA) pada dataset Iris.
3. Melatih dan mengevaluasi model baseline **KNN (`k=5`)** menggunakan Confusion Matrix dan Classification Report.
4. Menganalisis pengaruh nilai `k` (`1..20`) terhadap *overfitting* dan *underfitting*.
5. Menguji dampak perubahan rasio `test_size` (`0.1`, `0.2`, `0.3`, `0.4`) terhadap akurasi model.

## Isi File
- `praktikum-bab-01-konsep-dasar-ml.ipynb` — Notebook Google Colab yang sudah dijalankan lengkap dengan output dan 4 grafik.
- `laporan-bab-01-konsep-dasar-ml.pdf` — Laporan praktikum dalam format PDF (5 halaman, memuat hasil dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan hasil eksperimen.

## Ringkasan Hasil Eksekusi
- **Baseline KNN (`k=5`, `test_size=0.2`, `stratify=y`):** Accuracy **0,9333** (93,33%, 28/30 benar), Macro Avg P=0,94 / R=0,93 / F1=0,93.
  - Setosa: P=1,00 | R=1,00 | F1=1,00
  - Versicolor: P=0,83 | R=1,00 | F1=0,91
  - Virginica: P=1,00 | R=0,80 | F1=0,89
- **Tuning nilai `k`:** `k=1` (train 1,0000, test 0,9667), `k=7` (train 0,9750, test 0,9667), dan `k=9..20` mencapai akurasi uji tertinggi **0,9667**.
- **Variasi `test_size` (`k=5`):** `0.1` (0,9333), `0.2` (0,9333), `0.3` (0,9111), `0.4` (0,9167).

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-01-konsep-dasar-ml.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Status praktikum Bab 1 sudah **selesai dijalankan** dan dilengkapi laporan PDF.
