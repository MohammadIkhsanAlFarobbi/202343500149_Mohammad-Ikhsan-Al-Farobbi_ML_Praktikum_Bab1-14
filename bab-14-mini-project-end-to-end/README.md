# Praktikum Bab 14: Mini Project End-to-End (CRISP-DM)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.
- **Universitas:** Universitas Indraprasta PGRI (UNINDRA)

## Deskripsi Singkat

Folder ini berisi dokumentasi dan kode praktikum **Bab 14: Mini Project End-to-End (CRISP-DM)** pada mata kuliah Machine Learning dengan topik **Prediksi Risiko Penyakit Jantung Menggunakan Machine Learning**.

- **Dataset:** Heart Disease UCI
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, Streamlit

## Tujuan Praktikum

1. Menerapkan seluruh 6 fase metodologi **CRISP-DM** dari *Business Understanding* hingga *Deployment*.
2. Membandingkan 4 algoritma kandidat: **Logistic Regression**, **Random Forest**, **SVM-RBF**, dan **Gradient Boosting**.
3. Melakukan optimasi hyperparameter menggunakan **GridSearchCV** di dalam `Pipeline`.
4. Mengimplementasikan model Machine Learning dalam aplikasi berbasis web menggunakan Streamlit.
5. Mendokumentasikan hasil Mini Project melalui laporan dan video presentasi.

## Isi File

- `praktikum-bab-14-mini-project-end-to-end.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-14-mini-project-end-to-end.pdf` — Laporan praktikum dalam format PDF yang berisi hasil eksekusi dan grafik dari Google Colab.
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum

- Perumusan masalah bisnis dan eksplorasi data (EDA).
- Pembersihan data, imputasi, *encoding*, dan *scaling* dalam `Pipeline`.
- Pelatihan baseline 4 model dan pemilihan kandidat terbaik.
- Hyperparameter tuning dengan `GridSearchCV` dan cross-validation.
- Evaluasi akhir pada data uji.
- Implementasi aplikasi menggunakan Streamlit.
- Penyusunan rekomendasi dan kesimpulan proyek.

## 🌐 Aplikasi Web Live (Streamlit)

Aplikasi prediksi risiko penyakit jantung dapat diakses secara online tanpa perlu instalasi maupun login:

👉 **[Buka Aplikasi Prediksi Risiko Penyakit Jantung](https://202343500149-mohammad-ikhsan-al-farobbimlpraktikumbab14-nnfhh.streamlit.app/)**

### Cara Menggunakan Aplikasi

1. Klik tautan di atas untuk membuka halaman aplikasi di browser. Jika muncul tombol **"Yes, get this app back up!"** karena aplikasi sedang tidur, klik tombol tersebut dan tunggu sekitar 30–60 detik.
2. Masukkan 13 data klinis pasien pada form yang tersedia (usia, jenis kelamin, tipe nyeri dada, tekanan darah, kolesterol, gula darah puasa, hasil EKG, detak jantung maksimum, dan lainnya).
3. Klik tombol **Prediksi Risiko**.
4. Aplikasi akan menampilkan **status risiko** (*Rendah / Berisiko*) beserta persentase probabilitas yang dihasilkan model.

> **Catatan:** Aplikasi ini dibuat untuk keperluan edukasi dan praktikum menggunakan dataset Heart Disease UCI (Cleveland). Hasil prediksi bukan merupakan diagnosis medis resmi.

## 🎥 Video Presentasi Mini Project (YouTube)

Video presentasi ini dibuat untuk memenuhi tugas Mini Project Machine Learning Bab 14 dengan topik **Prediksi Risiko Penyakit Jantung Menggunakan Machine Learning**.

👉 **[Tonton Video Presentasi Mini Project](https://youtu.be/IrY-ZMO41FE?si=I23mZfSMd1QfnEr9)**

### Materi Video Presentasi

- Pengenalan dataset Heart Disease UCI.
- Penerapan metodologi CRISP-DM.
- Eksplorasi dan preprocessing data.
- Perbandingan empat algoritma Machine Learning.
- Hyperparameter tuning menggunakan GridSearchCV.
- Cross-validation dan evaluasi performa model.
- Demonstrasi aplikasi prediksi menggunakan Streamlit.
- Kesimpulan hasil Mini Project.

> **Catatan:** Video presentasi dipublikasikan melalui YouTube sebagai dokumentasi tugas dan portofolio akademik.

## Panduan Menjalankan Notebook

1. Buka file notebook `.ipynb` menggunakan Google Colab.
2. Pilih **Runtime → Jalankan semua**.
3. Tunggu hingga seluruh proses eksekusi selesai.
4. Periksa hasil evaluasi model dan visualisasi grafik.
5. Simpan ulang notebook beserta outputnya melalui **File → Download → Download .ipynb**.

---

**Mini Project Machine Learning Bab 14**  
**Universitas Indraprasta PGRI (UNINDRA)**  
**2026**
