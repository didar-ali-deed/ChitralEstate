# ChitralEstate — Python Edition

A full-stack property discovery and listing application built with **Python, Flask, SQLAlchemy, Flask-Login, SQLite, Jinja2 and responsive CSS**. This branch replaces the original MERN implementation with a Python web application.

## Features

- Account registration, password hashing, sign-in, sign-out and persistent login sessions.
- Create, edit and delete property listings (owners only).
- Browse available properties with keyword, city, property type and price filters.
- Property detail pages with price, address, features and owner attribution.
- Save and unsave favorite properties.
- User dashboard for managing listings and saved properties.
- Responsive layouts for desktop and mobile.
- SQLite by default; configure another SQLAlchemy database URL through the environment.
- Basic automated tests with pytest and a health endpoint.

## Stack

| Layer | Technology |
|---|---|
| Application | Python 3.10+ / Flask |
| ORM and database | Flask-SQLAlchemy / SQLite |
| Authentication | Flask-Login / Werkzeug password hashing |
| Views | Jinja2 templates |
| UI | HTML, CSS and small amounts of browser-native JavaScript |
| Configuration | python-dotenv |
| Tests | pytest |

## Run locally

```bash
git clone https://github.com/didar-ali-deed/ChitralEstate.git
cd ChitralEstate
git checkout python-full-stack-migration
python -m venv .venv
```

Activate the virtual environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install dependencies and configure the application:

```bash
pip install -r requirements.txt
cp .env.example .env
```

Set a unique `SECRET_KEY` in `.env` before deployment. The default database is created under the Flask instance directory automatically on startup.

Start the development server:

```bash
python run.py
```

Open http://127.0.0.1:5000.

## Run tests

```bash
pytest
```

## Project structure

```text
ChitralEstate/
├── app/
│   ├── __init__.py          # Flask application factory and extensions
│   ├── auth.py              # Registration, login and logout
│   ├── models.py            # User, Property and favorites models
│   ├── properties.py        # Property and profile routes
│   ├── templates/
│   │   ├── auth/
│   │   └── properties/
│   └── static/css/style.css
├── tests/test_app.py
├── config.py
├── run.py
├── requirements.txt
└── .env.example
```

## Routes

| Method | Path | Access | Purpose |
|---|---|---|---|
| GET | `/` | Public | Browse and filter properties |
| GET/POST | `/signup` | Public | Register an account |
| GET/POST | `/login` | Public | Sign in |
| POST | `/logout` | Authenticated | Sign out |
| GET | `/property/<id>` | Public | Property details |
| GET/POST | `/property/new` | Authenticated | Publish a listing |
| GET/POST | `/property/<id>/edit` | Owner | Edit a listing |
| POST | `/property/<id>/delete` | Owner | Delete a listing |
| POST | `/property/<id>/favorite` | Authenticated | Toggle saved listing |
| GET | `/profile` | Authenticated | User dashboard |
| GET | `/about` | Public | About page |
| GET | `/health` | Public | Health check |

## Deployment notes

This is a functional application foundation, not a fully hardened production service. Before public deployment:

- Set a strong secret key and enable secure cookies behind HTTPS.
- Add CSRF protection to every state-changing form and rate limiting to authentication endpoints.
- Use a managed production database and migrations rather than relying on automatic `create_all()`.
- Add validated image uploads backed by object storage; current listings accept an image URL only.
- Add moderation, contact workflows, audit logging, backups and operational monitoring.
- Review privacy, property verification and local legal requirements.

The default SQLite database is suitable for local development and small demos. For production, set `DATABASE_URL` to a supported SQLAlchemy connection string.
