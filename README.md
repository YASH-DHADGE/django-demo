# Django Notes Demo

A clean, self-contained REST API backend built with **Django 5.2**, **SQLite**, and **Django Admin**.

## Features

- Full CRUD JSON REST API for notes (`GET`, `POST`, `PATCH`, `PUT`, `DELETE`)
- Filtering by `category` (`general`, `work`, `learning`, `personal`), `is_pinned`, and keyword `search`
- Built-in Django Admin panel (`/admin/`) for managing notes visually
- SQLite persistence (`db.sqlite3`)

## Project Structure

```text
django-demo/
├── config/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py      # Django configuration & SQLite setup
│   ├── urls.py          # Root, health, admin, and API routes
│   └── wsgi.py
├── notes/
│   ├── __init__.py
│   ├── admin.py         # Admin registration for Note
│   ├── apps.py
│   ├── migrations/
│   ├── models.py        # Note model with categories & pin flag
│   ├── urls.py          # /api/notes/ routes
│   └── views.py         # JSON CRUD API views
├── manage.py
├── requirements.txt
└── README.md
```

## Setup & Run

```powershell
# 1. Create and activate a virtual environment (optional)
python -m venv .venv
.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py makemigrations notes
python manage.py migrate

# 4. (Optional) Create an admin user for /admin/
python manage.py createsuperuser

# 5. Run the development server
python manage.py runserver 8001
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/` | Welcome message & links |
| `GET` | `/health/` | Health check |
| `GET` | `/admin/` | Django Admin interface |
| `GET` | `/api/notes/` | List notes (supports `?category=`, `?is_pinned=`, `?search=`) |
| `POST` | `/api/notes/` | Create a new note |
| `GET` | `/api/notes/{id}/` | Retrieve a single note |
| `PATCH` / `PUT` | `/api/notes/{id}/` | Update a note |
| `DELETE` | `/api/notes/{id}/` | Delete a note |
