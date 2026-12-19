# Praktikum Bab 14: Mini Project End-to-End (CRISP-DM)

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 14: Mini Project End-to-End (CRISP-DM)** pada mata kuliah Machine Learning.

- **Dataset:** Heart Disease UCI
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Menerapkan seluruh 6 fase metodologi **CRISP-DM** dari *Business Understanding* hingga *Deployment/Evaluation*.
2. Membandingkan 4 algoritma kandidat: **Logistic Regression**, **Random Forest**, **SVM-RBF**, dan **Gradient Boosting**.
3. Melakukan optimasi hyperparameter terbaik menggunakan **GridSearchCV** di dalam `Pipeline`.

## Isi File
- `praktikum-bab-14-mini-project-end-to-end.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-14-mini-project-end-to-end.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Perumusan masalah bisnis dan eksplorasi data (EDA).
- Pembersihan data, imputasi, *encoding*, dan *scaling* dalam `Pipeline`.
- Pelatihan baseline 4 model dan pemilihan kandidat terbaik.
- Hyperparameter tuning dengan `GridSearchCV` dan evaluasi akhir pada data uji.
- Penyusunan rekomendasi dan kesimpulan proyek.

## 🌐 Aplikasi Web Live (Streamlit)

Aplikasi prediksi risiko penyakit jantung sudah dapat diakses langsung secara online tanpa perlu instalasi maupun login:

👉 **[Buka Aplikasi Prediksi Risiko Penyakit Jantung](https://202343500149-mohammad-ikhsan-al-farobbimlpraktikumbab14-nnfhh.streamlit.app/)**

### Cara Menggunakan Aplikasi
1. Klik tautan di atas untuk membuka halaman aplikasi di browser. *(Jika muncul tombol **"Yes, get this app back up!"** karena aplikasi sedang tidur, klik tombol tersebut dan tunggu sekitar 30–60 detik).*
2. Masukkan 13 data klinis pasien pada form yang tersedia (usia, jenis kelamin, tipe nyeri dada, tekanan darah, kolesterol, gula darah puasa, hasil EKG, detak jantung maksimum, dan lainnya).
3. Klik tombol **Prediksi Risiko**.
4. Aplikasi akan langsung menampilkan **status risiko** (*Rendah / Berisiko*) beserta **persentase probabilitasnya**.

> **Catatan:** Aplikasi ini dibuat untuk keperluan **edukasi dan praktikum** menggunakan dataset Heart Disease UCI (Cleveland), sehingga hasil prediksi bukan merupakan diagnosis medis resmi.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
