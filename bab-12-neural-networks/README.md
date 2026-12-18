# Praktikum Bab 12: Neural Networks (MLPClassifier)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 12: Neural Networks (MLPClassifier)** pada mata kuliah Machine Learning.

- **Dataset:** Digits 8×8 (`load_digits`, 1.797 gambar angka 0–9)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Membangun jaringan saraf tiruan (*Multi-Layer Perceptron*) menggunakan `MLPClassifier`.
2. Membandingkan fungsi aktivasi (`relu`, `tanh`, `logistic`) dan *optimizer* (`adam`, `sgd`).
3. Menerapkan **early stopping** untuk mencegah *overfitting* dan memantau kurva *loss*.

## Isi File
- `praktikum-bab-12-neural-networks.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-12-neural-networks.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Eksplorasi dan visualisasi sampel citra Digits 8×8.
- Normalisasi data dan pelatihan baseline `MLPClassifier`.
- Perbandingan aktivasi, optimizer, serta pengaruh `early_stopping`.
- Evaluasi akurasi, Confusion Matrix, dan kurva *loss*.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-12-neural-networks.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
