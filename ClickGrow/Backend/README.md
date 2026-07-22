# ClickGrown Django backend

## Run locally

```powershell
cd Backend
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The default database is `db.sqlite3`.

## API endpoints

- `GET /api/auth/me/` — current authentication state.
- `POST /api/strategy-calls/` — saves a validated strategy-call request.
- `POST /api/newsletter/` — saves a newsletter subscription.

Both POST endpoints accept standard form data or JSON and return JSON responses. The Django admin at `/admin/` lets staff manage enquiries and subscribers after creating a superuser with `python manage.py createsuperuser`.
