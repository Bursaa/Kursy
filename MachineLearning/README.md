# Machine Learning — ćwiczenia

Przykłady uczenia nadzorowanego (`SUPERVISED`: KNN, regresja liniowa, SVM)
oraz klasteryzacji (`UNSUPERVISED`: K-means). Dane wykorzystywane przez część
przykładów znajdują się obok ich skryptów.

## Uruchomienie

Przykład KNN, w PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install numpy pandas scikit-learn
cd "SUPERVISED\KNN"
python KNN_working.py
```

Pozostałe skrypty mogą wymagać dodatkowo TensorFlow, Keras lub matplotlib.
Uruchamiaj je z katalogu, w którym znajdują się używane przez nie pliki
danych. Starsze przykłady mogą wymagać zgodnych wersji bibliotek. Nie otwieraj
plików pickle pochodzących z niezaufanych źródeł.
