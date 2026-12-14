# Selenium tutorial

Dwa przykłady automatyzacji przeglądarki Chrome: wyszukiwanie w Google
(`tutorial1.py`) i bot do gry Cookie Clicker (`cookie_clicker_bot.py`).

## Uruchomienie

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install selenium
python tutorial1.py
```

Potrzebne są Chrome oraz pasujący ChromeDriver. Skrypty mają na stałe
ustawioną ścieżkę do `chromedriver.exe` — dostosuj ją przed uruchomieniem.
Wymagają internetu; zmiany stron i ich selektorów mogą przerwać działanie.
