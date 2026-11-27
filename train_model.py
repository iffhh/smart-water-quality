
# Import library
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer #
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Membaca dataset
data = pd.read_csv("water_potability.csv")

# Memisahkan fitur dan target
X = data.drop("Potability", axis=1)
y = data["Potability"]

# Membagi data menjadi data latih dan data uji
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Membuat model Decision Tree
model = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("classifier", DecisionTreeClassifier(
        criterion="gini",
        max_depth=5,
        random_state=42
    ))
])

# Melatih model
model.fit(X_train, y_train)

# Melakukan prediksi pada data uji
y_pred = model.predict(X_test)

# Evaluasi model
print("AKURASI MODEL:", accuracy_score(y_test, y_pred))
print("\nLAPORAN KLASIFIKASI:")
print(classification_report(y_test, y_pred))
print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_test, y_pred))

# Menyimpan model
with open("model_water.pkl", "wb") as file:
    pickle.dump(model, file)

print("\nModel berhasil disimpan!")
