# freepass

Projet Django — système d'identification (NFC + empreinte) — Web (backend + admin + basic UI).

## Installation (quick start)

1. python -m venv .venv
2. source .venv/bin/activate
3. pip install -r requirements.txt
4. cp .env.example .env && edit if needed
5. python manage.py makemigrations
6. python manage.py migrate
7. python manage.py createsuperuser
8. python manage.py runserver

API root: http://127.0.0.1:8000/

Notes:
- DB = SQLite (`db.sqlite3`) — use WAL (recommended).
- For production: set DEBUG=False, configure ALLOWED_HOSTS and HTTPS.
