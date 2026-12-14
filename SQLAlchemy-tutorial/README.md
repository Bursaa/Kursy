# SQLAlchemy tutorial

Przykład modeli użytkowników, wpisów i polubień oraz zapytań SQLAlchemy
korzystających z lokalnej bazy SQLite.

## Uruchomienie

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install sqlalchemy
python sqlalch.py
```

Skrypt tworzy tabele w `socialDB.db`, jeśli jeszcze ich nie ma, i wykonuje
przykładowe zapytanie. Baza jest lokalna i ignorowana przez Git; nowa baza
nie zawiera wcześniejszych rekordów.
