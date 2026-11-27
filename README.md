# Smart Water Quality

Aplikasi Prediksi Kualitas Air Menggunakan Algoritma Decision Tree.

## Masalah yang Diselesaikan

Proyek ini adalah aplikasi sistem cerdas sederhana untuk memprediksi kategori kualitas air berdasarkan sembilan parameter kualitas air.

Aplikasi menerima nilai parameter air dari pengguna, kemudian menggunakan model Machine Learning dengan algoritma Decision Tree untuk menghasilkan prediksi Potable (1) atau Not Potable (0).

## Dataset

- **Nama dataset:** Water Potability
- **Sumber:** Kaggle – Aditya Kadiwal
- **Link:** https://www.kaggle.com/datasets/adityakadiwal/water-potability
- **Lisensi:** Periksa dan tuliskan lisensi sesuai informasi pada halaman dataset Kaggle.
- **Jumlah data:** 3.276 baris
- **Jumlah kolom:** 10 kolom (9 fitur dan 1 target)

### Fitur Dataset

1. pH
2. Hardness
3. Solids
4. Chloramines
5. Sulfate
6. Conductivity
7. Organic_carbon
8. Trihalomethanes
9. Turbidity

Kolom target adalah `Potability`, dengan keterangan:
- 0 = Not Potable
- 1 = Potable

## Metode

Metode yang digunakan adalah Machine Learning dengan algoritma Decision Tree Classifier.

Tahapan pengolahan data:

1. Membaca dataset menggunakan Pandas.
2. Memisahkan fitur dan target.
3. Membagi dataset menjadi 80% data latih dan 20% data uji.
4. Mengatasi nilai kosong menggunakan SimpleImputer dengan strategi median.
5. Melatih model menggunakan Decision Tree Classifier.
6. Melakukan prediksi dan evaluasi model.
7. Menyimpan model ke dalam file `model_water.pkl`.

Pengaturan model:
- Criterion: Gini
- Max Depth: 5
- Random State: 42

## Hasil & Evaluasi

Evaluasi dilakukan menggunakan data uji sebanyak 656 sampel.

Hasil pengujian:

- Accuracy: 64,63%

Classification Report:

| Kelas | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| 0 (Not Potable) | 0,65 | 0,93 | 0,76 | 400 |
| 1 (Potable) | 0,64 | 0,21 | 0,32 | 256 |

Confusion Matrix:

```text
[[370  30]
 [202  54]]
```
370 : benar, tidak layak
30 : salah, prediksi layak
202 : salah, prediksi tidak layak
54 : benar, layak

Hasil menunjukkan bahwa model lebih baik mengenali kelas Not Potable dibandingkan kelas Potable. Model ini masih memiliki keterbatasan dalam mengenali sampel kelas Potable.

## Cara Menjalankan

### 1. Instal library

```bash
python -m pip install -r requirements.txt
```

### 2. Melatih model (jika ingin membuat ulang model)

```bash
python train_model.py
```

Perintah tersebut akan melatih model dan menghasilkan file `model_water.pkl`.

### 3. Menjalankan aplikasi Django

```bash
python manage.py runserver
```

aplikasi dibuka melalui browser pada alamat:

```text
http://127.0.0.1:8000/
```

## Refleksi Singkat

Proyek ini bias menghasilkan aplikasi prediksi kualitas air menggunakan algoritma Decision Tree dan framework Django.

Keterbatasannya adalah nilai evaluasi model belum optimal, terutama pada recall kelas Potable. Selain itu, hasil prediksi hanya berdasarkan pola dalam dataset dan tidak dapat dijadikan sertifikasi bahwa air aman untuk diminum.

Kedepannya, model bisa diperbaiki agar hasil prediksinya lebih baik dan menggunakan data pengujian kualitas air yang lebih sesuai.