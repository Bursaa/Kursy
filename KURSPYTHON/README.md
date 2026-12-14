# Kurs Python

Niezależne przykłady obejmujące podstawy Pythona, NumPy, Pygame, gniazda
sieciowe, rozpoznawanie mowy, wysyłanie e-maili i inne eksperymenty.

## Uruchomienie

Utwórz środowisko i uruchom wybrany plik z jego katalogu, np.:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
cd "Python Podstawy"
python funkcje.py
```

Zależności są różne dla poszczególnych przykładów; sprawdź importy wybranego
skryptu i zainstaluj potrzebne biblioteki, np. `numpy` lub `pygame`. Przykłady
sieciowe mogą wymagać najpierw uruchomienia serwera, a przykłady audio —
mikrofonu i dodatkowych bibliotek systemowych.

Przed uruchomieniem lub publikacją skryptów sieciowych, e-mailowych i
finansowych sprawdź konfigurację i usuń prywatne dane oraz klucze.
W szczególności `RSI_MAX.py` zawiera zapisane w kodzie dane dostępowe Binance:
przed publikacją usuń je i unieważnij lub zmień te klucze.
