# Praktikum Bab 13: Convolutional Neural Networks (CNN)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 13: Convolutional Neural Networks (CNN)** pada mata kuliah Machine Learning.

- **Dataset:** CIFAR-10 subset (`keras.datasets.cifar10`)
- **Tools & Library:** Python, NumPy, Matplotlib, TensorFlow / Keras

## Tujuan Praktikum
1. Membangun arsitektur **CNN** dasar (`Conv2D`, `MaxPooling2D`, `Flatten`, `Dense`).
2. Menerapkan teknik regularisasi **Dropout (0.5)** untuk menekan *overfitting*.
3. Menguji dampak **Data Augmentation** terhadap generalisasi model pada data uji.

## Isi File
- `praktikum-bab-13-convolutional-neural-networks.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-13-convolutional-neural-networks.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Pemuatan subset dataset CIFAR-10 dan normalisasi piksel.
- Pembangunan serta pelatihan model CNN dasar.
- Penambahan Dropout dan Data Augmentation (disarankan memakai GPU T4 di Google Colab).
- Evaluasi kurva *training/validation accuracy & loss*.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-13-convolutional-neural-networks.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Untuk mempercepat pelatihan CNN, aktifkan GPU di Google Colab lewat **Runtime → Ubah jenis runtime → GPU T4** sebelum menjalankan semua sel.
