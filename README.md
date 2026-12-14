# Kursy i ćwiczenia programistyczne

Zbiór niezależnych kursów i eksperymentów. Każdy katalog ma własny opis i
uruchamia się osobno; nie ma wspólnej aplikacji ani zestawu zależności.

| Materiał | Zawartość |
| --- | --- |
| [C++](C++/README.md) | Podstawy, programowanie obiektowe i ćwiczenia konsolowe. |
| [django_tutorial](django_tutorial/README.md) | Aplikacja Django z listami i rejestracją. |
| [fast-api tutorial](fast-api%20tutorial/Readme.md) | Przykładowe API magazynowe FastAPI. |
| [Kivy-tutorial](Kivy-tutorial/README.md) | Przykłady interfejsów Kivy i formularz logowania. |
| [KURSPYTHON](KURSPYTHON/README.md) | Podstawy Pythona, NumPy, Pygame, sieci i inne ćwiczenia. |
| [MachineLearning](MachineLearning/README.md) | Regresja, klasyfikacja i klasteryzacja. |
| [React-tutorial](React-tutorial/README.md) | Materiały React i Redux z wieloma osobnymi aplikacjami. |
| [Selenium-Tutorial](Selenium-Tutorial/README.md) | Automatyzacja Chrome za pomocą Selenium. |
| [SQLAlchemy-tutorial](SQLAlchemy-tutorial/README.md) | Modele i zapytania SQLAlchemy z SQLite. |

## Skrypty w tym katalogu

- `Neural_fasion_recognition.py` — klasyfikacja Fashion-MNIST z TensorFlow.
- `Text_Classification.py` — klasyfikacja tekstu z TensorFlow i Keras.
- `text.txt` — plik tekstowy związany z ćwiczeniami.

Skrypty wymagają osobnego środowiska Pythona; zależności obejmują TensorFlow,
NumPy oraz odpowiednio matplotlib lub `keras-preprocessing`. Zestawy danych
mogą zostać pobrane z internetu. Starsze przykłady mogą wymagać dobrania
zgodnych wersji bibliotek.

## Publikacja

Katalog `Kursy` jest przygotowany jako jeden zbiór materiałów do wspólnego
repozytorium. Zagnieżdżone katalogi `.git` dawnych repozytoriów kursowych
zostały usunięte; ich pliki robocze pozostają na miejscu.

Przed publikacją usuń dane dostępowe Binance zapisane w
`KURSPYTHON/RSI_MAX.py` i unieważnij lub zmień te klucze. Sprawdź również
pozostałe źródła, dane, historię Git i prawa do materiałów kursowych.
`.gitignore` nie usuwa sekretów z kodu ani plików już śledzonych przez Git.
