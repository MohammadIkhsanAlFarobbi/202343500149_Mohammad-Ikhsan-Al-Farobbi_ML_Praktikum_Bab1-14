# Praktikum Bab 8: Support Vector Machine (SVM) & Kernel Trick

- **Nama:** Mohammad Ikhsan Al Farobbi
- **NPM:** 202343500149
- **Kelas:** R7B
- **Mata Kuliah:** Machine Learning
- **Dosen Pengampu:** Nurfidah Dwitiyanti, M.Si.

## Deskripsi Singkat
Folder ini berisi dokumentasi dan kode praktikum **Bab 8: Support Vector Machine (SVM) & Kernel Trick** pada mata kuliah Machine Learning.

- **Dataset:** Breast Cancer Wisconsin (`load_breast_cancer`, 569 sampel, 30 fitur)
- **Tools & Library:** Python, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn

## Tujuan Praktikum
1. Membuktikan pentingnya `StandardScaler` pada SVM berbasis margin.
2. Membandingkan 4 kernel SVM: `linear`, `poly`, `rbf`, dan `sigmoid`.
3. Menganalisis dampak hyperparameter regularisasi `C` terhadap akurasi dan jumlah *support vectors*.
4. Mencari kombinasi `C` dan `gamma` optimal menggunakan `GridSearchCV` serta memvisualisasikan *decision boundary* 2D.

## Isi File
- `praktikum-bab-08-support-vector-machine.ipynb` — Notebook Google Colab berisi kode, eksplorasi data, visualisasi, eksperimen, dan kesimpulan.
- `laporan-bab-08-support-vector-machine.pdf` — Laporan praktikum dalam format PDF (diisi dengan hasil eksekusi dan grafik asli dari Google Colab).
- `README.md` — Ringkasan isi folder dan panduan singkat praktikum.

## Ringkasan Tahapan Praktikum
- Pengujian SVM RBF tanpa vs dengan `StandardScaler`.
- Perbandingan 4 kernel beserta barplot metrik dan Confusion Matrix.
- Eksperimen pengaruh nilai `C` (`0.01` hingga `1000`).
- Tuning `C` dan `gamma` dengan `GridSearchCV` + heatmap CV F1-Score.
- Visualisasi *decision boundary* 2D pada fitur `mean radius` dan `mean texture`.

## Cara Menjalankan
1. Unduh atau buka file `praktikum-bab-08-support-vector-machine.ipynb` di Google Colab.
2. Pilih menu **Runtime → Jalankan semua**.
3. Periksa seluruh tabel metrik, grafik, dan kesimpulan yang muncul.

> **Catatan:** Jalankan seluruh sel di Google Colab lewat **Runtime → Jalankan semua**, lalu simpan ulang file `.ipynb` beserta outputnya (`File → Download → Download .ipynb`).
