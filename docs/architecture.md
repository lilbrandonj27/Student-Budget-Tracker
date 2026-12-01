# Software architecture

PocketPlan uses a three-layer web architecture.

- **Presentation:** responsive HTML, CSS, Jinja templates, and small vanilla JavaScript enhancements.
- **Application:** Flask application factory and blueprints. Authentication handles registration, login, and logout. Budget routes handle dashboard queries, transaction CRUD, and CSV export.
- **Persistence:** Flask-SQLAlchemy ORM with SQLite locally and PostgreSQL in hosted deployment.

## Architecture diagram

```mermaid
flowchart TD
    A[Student browser<br/>HTML CSS JavaScript] -->|HTTPS request| B[Flask application]
    B --> C[Authentication blueprint]
    B --> D[Budget blueprint]
    C --> E[Flask-Login and CSRF]
    D --> F[SQLAlchemy ORM]
    E --> F
    F --> G[(SQLite local)]
    F --> H[(PostgreSQL cloud)]
    B --> I[Gunicorn]
    I --> J[Docker container]
    J --> K[Render web service]
    K --> H
```

## Request flow
Browser request → Flask route → authentication and validation → SQLAlchemy query or mutation → HTML template or CSV response.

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

## Database design
User has id, name, unique email, and password_hash. Transaction has id, user_id foreign key, kind, amount, category, description, occurred_on, and created_at. One User owns many Transactions.

## Security
Flask-Login protects private routes. Werkzeug hashes passwords. Flask-WTF supplies CSRF protection for forms. Transaction update/delete queries include both transaction ID and current user ID. Production must use a strong secret key and HTTPS.

## Deployment
Docker packages the Flask application and Gunicorn. Render builds the Docker image and connects a managed PostgreSQL database through DATABASE_URL. The configuration normalizes Render PostgreSQL URLs to the psycopg 3 driver.
