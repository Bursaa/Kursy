# Django tutorial

Przykładowa aplikacja Django z listami zadań, kontami i rejestracją.
Projekt i `manage.py` znajdują się w katalogu `mysite`.

## Uruchomienie

W PowerShell, z tego katalogu:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install "Django>=4.2,<5" django-crispy-forms crispy-bootstrap4
cd mysite
python manage.py migrate
python manage.py runserver
```

Aplikacja jest dostępna pod adresem `http://127.0.0.1:8000/`. Lokalna baza
SQLite nie jest przeznaczona do publikacji. Ustawienia są demonstracyjne:
przed wdrożeniem zmień klucz Django i wyłącz tryb debugowania.
