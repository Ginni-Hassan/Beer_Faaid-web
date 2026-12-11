# BeerFaa'id

BeerFaa'id is a Django application for farmer profiles, local produce listings, and buyer requests. It uses SQLite for local development.

## Run locally on Windows

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in a browser. Create an admin account with `python manage.py createsuperuser` to manage marketplace products, farmer profiles, and buyer requests at `/admin/`.

The local development settings use SQLite and `DEBUG=True`. Before deployment, set `DJANGO_SECRET_KEY` to a secure secret, set `DJANGO_DEBUG=False`, and set `DJANGO_ALLOWED_HOSTS` to the site's host names.
