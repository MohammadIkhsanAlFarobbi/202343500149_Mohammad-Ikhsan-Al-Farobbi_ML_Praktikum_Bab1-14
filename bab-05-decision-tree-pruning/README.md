# Praktikum Bab 5: Decision Tree & Pruning (Pre-Pruning vs Post-Pruning)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 5: Decision Tree & Pruning (Pre-Pruning vs Post-Pruning)** pada mata kuliah Machine Learning.

- **Dataset:** Breast Cancer Wisconsin (`load_breast_cancer`, 569 sampel, 30 fitur)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Menganalisis fenomena *overfitting* pada pohon keputusan tanpa batas kedalaman.
2. Menerapkan **pre-pruning** melalui parameter `max_depth` dan `min_samples_leaf`.
3. Menerapkan **post-pruning** menggunakan *cost-complexity pruning* (`ccp_alpha`).
4. Membandingkan pohon penuh, pohon *pre-pruned*, pohon *post-pruned*, dan **Random Forest**.

## Isi File
- `praktikum-bab-05-decision-tree-pruning.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-05-decision-tree-pruning.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Eksplorasi dataset Breast Cancer dan pembagian data latih/uji.
- Eksperimen `max_depth` dan `min_samples_leaf` serta visualisasi pohon dengan `plot_tree`.
- Eksperimen jalur pruning `ccp_alpha` beserta grafik ukuran pohon dan akurasi.
- Perbandingan akhir 4 model lengkap dengan 4 Confusion Matrix dan *Top 10 Feature Importance*.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-05-decision-tree-pruning.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
