
import pickle
import pandas as pd

from pathlib import Path
from django.shortcuts import render


# Mengambil model Decision Tree
BASE_DIR = Path(__file__).resolve().parent.parent

LOKASI_MODEL = BASE_DIR / "model_water.pkl"
LOKASI_DATASET = BASE_DIR / "water_potability.csv"

with open(LOKASI_MODEL, "rb") as file:
    model = pickle.load(file)


def beranda(request):
    hasil = None

    # Membaca dataset
    data = pd.read_csv(LOKASI_DATASET)

    # ==================================
    # 1. PROSES PREDIKSI KUALITAS AIR
    # ==================================

    if request.method == "POST":
        data_input = {
            "ph": [float(request.POST["ph"])],
            "Hardness": [float(request.POST["Hardness"])],
            "Solids": [float(request.POST["Solids"])],
            "Chloramines": [float(request.POST["Chloramines"])],
            "Sulfate": [float(request.POST["Sulfate"])],
            "Conductivity": [float(request.POST["Conductivity"])],
            "Organic_carbon": [float(request.POST["Organic_carbon"])],
            "Trihalomethanes": [float(request.POST["Trihalomethanes"])],
            "Turbidity": [float(request.POST["Turbidity"])],
        }

        df_input = pd.DataFrame(data_input)
        prediksi = model.predict(df_input)[0]

        if prediksi == 1:
            hasil = "Berpotensi Layak Minum"
        else:
            hasil = "Berpotensi Tidak Layak Minum"

    # ==================================
    # 2. DATA VISUALISASI
    # ==================================

    fitur = [
        "ph", "Hardness", "Solids", "Chloramines",
        "Sulfate", "Conductivity", "Organic_carbon",
        "Trihalomethanes", "Turbidity"
    ]

    # Diagram batang dan pie chart
    jumlah_kategori = data["Potability"].value_counts().reindex(
        [0, 1], fill_value=0
    )

    # Histogram nilai pH
    distribusi_ph = pd.cut(
        data["ph"].dropna(),
        bins=10
    )

    jumlah_ph = distribusi_ph.value_counts().sort_index()

    # Line graph jumlah data kosong
    nilai_kosong = data[fitur].isnull().sum()

    grafik = {
        "kategori_labels": ["Not Potable", "Potable"],
        "kategori_data": jumlah_kategori.tolist(),

        "ph_labels": [str(x) for x in jumlah_ph.index],
        "ph_data": jumlah_ph.tolist(),

        "kosong_labels": fitur,
        "kosong_data": nilai_kosong.tolist(),
    }

    # ==================================
    # 3. MENAMPILKAN DASHBOARD
    # ==================================

    return render(
        request,
        "prediksi/index.html",
        {
            "hasil": hasil,
            "grafik": grafik,
        }
    )
