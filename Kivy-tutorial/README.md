# Kivy tutorial

Zestaw ćwiczeń z interfejsów Kivy: skrypty `main1.py`–`main6.py` oraz
odpowiadające im pliki `.kv`. Katalog `GUI` zawiera osobny przykład logowania.

## Uruchomienie

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install kivy
python main1.py
```

Inne przykłady uruchamiaj analogicznie, pozostając w katalogu kursu.
Przykład logowania wymaga lokalnego pliku z danymi użytkowników:

```powershell
cd GUI
if (-not (Test-Path users.txt)) { New-Item -ItemType File -Name users.txt }
python main.py
```

Plik `users.txt` przechowuje hasła jawnym tekstem i jest ignorowany przez Git.
Przykład służy wyłącznie do nauki, nie do produkcyjnego uwierzytelniania.
