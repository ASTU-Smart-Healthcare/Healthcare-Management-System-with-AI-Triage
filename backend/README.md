# Login and roles

## Run
    python -m venv venv
    source venv/bin/activate          # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser  # gets the Administrator role
    python manage.py runserver
    pytest

SQLite is used unless DB_NAME (and DB_USER, DB_PASSWORD, DB_HOST, DB_PORT) is set.

## API
Send `Authorization: Token <token>` on protected requests.

| Method | URL | Who | Body |
|---|---|---|---|
| POST | /api/auth/register/ | anyone | username, email, password, first_name, last_name |
| POST | /api/auth/login/ | anyone | username, password |
| POST | /api/auth/logout/ | logged in | |
| GET | /api/auth/me/ | logged in | |
| GET, POST | /api/users/ | admin | register fields plus role |
| PATCH | /api/users/{id}/ | admin | role, is_active |

## Not included yet
Token expiry, password reset, audit logging, per-record permissions, deployment settings (HTTPS).
