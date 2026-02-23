# Ticket Raiser

A Django-based Ticket Raiser API for creating, listing, updating and managing support tickets.

## Summary
Ticket Raiser provides a REST API (Django REST Framework) to manage tickets, with authentication, pagination and basic caching. It includes a Django project and at least one app (complain/ticket) for ticket models, serializers and views.

## Repository layout (typical)
- env/ or .venv/ — local Python virtual environment (not committed)
- ticket/ — Django project root
  - manage.py
  - ticket/ — project settings, URLs, ASGI/WGSI
  - complain/ — app with models, serializers, views, tests, migrations
- requirements.txt
- README.md
- .gitignore

Adjust paths if your layout differs.

## Prerequisites (Windows)
- Python 3.11+ recommended
- pip
- (optional) Git

## Quick setup (development, Windows)
1. Open PowerShell in project root: `cd "C:\Users\reolo\OneDrive\Desktop\Ticket Raiser"`
2. Create & activate virtualenv:
   powershell:
   - `python -m venv env`
   - `.\env\Scripts\Activate.ps1` (or `env\Scripts\activate` for cmd)
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Configure environment variables:
   - Copy `.env.example` to `.env` (if present) and set SECRET_KEY, DATABASE_URL, DEBUG, etc.
5. Apply migrations:
   - `python ticket\manage.py migrate`
6. Create a superuser:
   - `python ticket\manage.py createsuperuser`
7. Run server:
   - `python ticket\manage.py runserver`

## Running tests & linters
- Tests: `python ticket\manage.py test`
- Lint (if configured): `flake8` / `black .`

## Key features
- REST endpoints for Ticket CRUD (check ticket/complain/views.py and ticket/complain/serializers.py)
- Authentication (likely JWT via djangorestframework-simplejwt or DRF token auth)
- Pagination (PageNumberPagination)
- Optional caching on list endpoints
- Admin interface: `/admin/` (after creating superuser)

## Configuration notes
- Use SQLite for quick dev (default) or configure DATABASES in ticket/ticket/settings.py for Postgres/MySQL.
- Keep SECRET_KEY out of source control. Use `.env` and load with python-dotenv or django-environ.
- STATIC and MEDIA should be configured for production; collect static files: `python ticket\manage.py collectstatic`

## Deployment (high-level)
- Use Gunicorn/Uvicorn + nginx (or a PaaS like Heroku)
- Set DEBUG=False, configure allowed hosts, secure SECRET_KEY and DB credentials
- Use whitenoise or external static hosting for static files

## Development workflow
- Create feature branches: `git checkout -b feat/your-feature`
- Run tests & linters locally before committing
- Keep migrations consistent: `python ticket\manage.py makemigrations` then `migrate`

## Useful commands
- `python ticket\manage.py runserver`
- `python ticket\manage.py makemigrations`
- `python ticket\manage.py migrate`
- `python -m pip freeze > requirements.txt`

## Contributing
- Fork repository, open a PR with tests and description.
- Follow coding standards and add tests for new features.

## Troubleshooting
- Permission errors when activating venv: run PowerShell as Administrator or set execution policy: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- DB errors: ensure DATABASES setting and env vars are correct

## License & authors
Add your license and author/maintainer contact here.
