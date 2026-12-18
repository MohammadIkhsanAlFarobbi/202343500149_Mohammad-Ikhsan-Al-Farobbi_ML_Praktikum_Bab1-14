# Praktikum Bab 2: Workflow CRISP-DM & Bias-Variance Trade-off

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi, kode, dan laporan praktikum **Bab 2: Workflow CRISP-DM & Bias-Variance Trade-off** pada dataset *imbalanced* 80/20 menggunakan **Logistic Regression** dan **Decision Tree**.

- **Dataset:** Dataset sintetis *imbalanced* 80/20 (1.000 sampel, 12 kolom, 0 *missing values*; kelas 0 = 797 sampel / 79,7%, kelas 1 = 203 sampel / 20,3%)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Memetakan alur kerja praktikum ke dalam 6 fase metodologi **CRISP-DM**.
2. Membuktikan pentingnya `stratify=y` pada pembagian data latih dan uji untuk dataset tidak seimbang.
3. Membandingkan **Logistic Regression** (`default` vs `balanced`) dan **Decision Tree** (`default` vs `balanced`) menggunakan Confusion Matrix dan F1-Score.
4. Menganalisis **Bias-Variance Trade-off** melalui *Learning Curve* dan eksperimen `max_depth` (`1..14`).

## Isi File
- `praktikum-bab-02-crisp-dm-bias-variance.ipynb` — Notebook Google Colab yang sudah dijalankan lengkap dengan output dan 5 grafik.
- `laporan-bab-02-crisp-dm-bias-variance.pdf` — Laporan praktikum dalam format PDF (6 halaman, memuat hasil dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan hasil eksperimen.

## Ringkasan Hasil Eksekusi
- **Perbandingan split (`random_state=7`):** keseluruhan `0.797 / 0.203`, tanpa `stratify` `0.800 / 0.200`, dengan `stratify` `0.795 / 0.205`.
- **Perbandingan 4 model (800 train / 200 test):**
  - `LogReg (default)`: Acc **0,7950** | P 0,5000 | R 0,3415 | F1 0,4058
  - `LogReg (balanced)`: Acc **0,7700** | P 0,4615 | R **0,7317** | F1 0,5660
  - `Decision Tree (default)`: Acc **0,8600** | P **0,6857** | R 0,5854 | F1 **0,6316**
  - `Decision Tree (balanced)`: Acc **0,8250** | P 0,6071 | R 0,4146 | F1 0,4928
- **Eksperimen `max_depth` (`1..14`):** `max_depth=1` *underfitting* (0,0000 / 0,0000), `max_depth=3` mulai seimbang (0,7210 / 0,5676), `max_depth=9` (0,9750 / 0,6216), dan `max_depth=11–14` menunjukkan *overfitting* (train 0,9938–1,0000 vs test 0,6316).

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-02-crisp-dm-bias-variance.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Status praktikum Bab 2 sudah **selesai dijalankan** dan dilengkapi laporan PDF.
