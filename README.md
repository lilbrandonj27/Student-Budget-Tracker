# PocketPlan — Student Budget Tracker

**Prepared by:** Brandon Jones  
**Project:** Individual Cloud-Based Web Application

PocketPlan is a student-focused Flask web application for tracking income and expenses. It includes account registration, authenticated transaction management, monthly totals, category summaries, and CSV export.

## Repository contents
- `app/` — Flask application, models, authentication and budget routes, Jinja templates, CSS, and JavaScript
- `tests/` — automated pytest tests
- `docs/` — product vision, persona, scenarios, user stories, architecture diagram, database design, report, testing plan, and demo outline
- `.github/workflows/tests.yml` — automated test workflow
- `Dockerfile`, `docker-compose.yml` — containerization
- `render.yaml` — Render deployment Blueprint
- `requirements.txt` — Python dependencies

## Features
- Register and sign in with hashed passwords
- Monthly dashboard for income, expenses, and remaining balance
- Add, edit, and delete transactions
- Categorize expenses and filter by month
- Export personal transaction history to CSV
- Per-user transaction isolation and CSRF protection

## Technology
Python 3.12, Flask, Flask-SQLAlchemy, Flask-Login, Flask-WTF, SQLite locally, PostgreSQL for cloud deployment, pytest, Docker, GitHub Actions, and Render.

## Run locally (Mac/Linux)
```bash
git clone https://github.com/lilbrandonj27/Student-Budget-Tracker.git
cd Student-Budget-Tracker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set SECRET_KEY to a long random value
python run.py
```
Open http://127.0.0.1:5000 in a browser. Keep the terminal window open while using the local website.

## Run tests
```bash
pytest -q
```
GitHub Actions also runs pytest on pushes and pull requests. Check the Actions tab for the latest result.

## Run with Docker
```bash
docker compose up --build
```
Open http://localhost:5000.

## Deploy to Render
The `render.yaml` Blueprint defines a Docker web service and PostgreSQL database. Connect this GitHub repository to Render, review the resources, deploy, then smoke-test registration and the transaction workflows. The public product URL is **pending deployment** and must be added to the project report after verification.

## Project documentation
- [Product vision and opportunity](docs/product-definition.md)
- [Persona, scenarios, and user stories](docs/user-stories.md)
- [Architecture diagram and route design](docs/architecture.md)
- [Database design](docs/database-design.md)
- [Testing plan](docs/testing.md)
- [Demo outline](docs/demo-outline.md)
- [Project report](docs/project-report.md)

## Main routes
| Method | Route | Purpose |
|---|---|---|
| GET/POST | /auth/register | Create account |
| GET/POST | /auth/login | Sign in |
| POST | /auth/logout | Sign out |
| GET | /dashboard | Monthly dashboard |
| GET/POST | /transactions/new | Add transaction |
| GET/POST | /transactions/<id>/edit | Edit own transaction |
| POST | /transactions/<id>/delete | Delete own transaction |
| GET | /transactions/export.csv | Export personal CSV |

Educational project only. Not financial, tax, or investment advice.
