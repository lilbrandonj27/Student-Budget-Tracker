# Software architecture

PocketPlan uses a three-layer web architecture.

- **Presentation:** responsive HTML, CSS, Jinja templates, and small vanilla JavaScript enhancements.
- **Application:** Flask application factory and blueprints. Authentication handles registration, login, and logout. Budget routes handle dashboard queries, transaction CRUD, and CSV export.
- **Persistence:** Flask-SQLAlchemy ORM with SQLite locally and PostgreSQL in hosted deployment.

## Request flow
Browser → Flask route → authentication and validation → SQLAlchemy query or mutation → HTML template or CSV response.

## Routes
| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET/POST | /auth/register | Public | Register account |
| GET/POST | /auth/login | Public | Authenticate |
| POST | /auth/logout | Authenticated | End session |
| GET | /dashboard | Authenticated | Monthly summary |
| GET/POST | /transactions/new | Authenticated | Create transaction |
| GET/POST | /transactions/<id>/edit | Owner only | Update transaction |
| POST | /transactions/<id>/delete | Owner only | Delete transaction |
| GET | /transactions/export.csv | Authenticated | Export own records |

## Security
Flask-Login protects private routes. Werkzeug hashes passwords. Flask-WTF supplies CSRF protection for forms. Transaction update/delete queries include both transaction ID and current user ID. Production must use a strong secret key and HTTPS.

## Deployment
Docker packages the Flask application and Gunicorn. Render can build the Docker image and connect a managed PostgreSQL database through DATABASE_URL.
