# PocketPlan — Student Budget Tracker

**Author:** Brandon Jones

A student-focused Flask budget tracker with account registration, monthly income/expense summaries, transaction CRUD, category totals, CSV export, automated tests, and Docker support.

## Quick start
```bash
git clone https://github.com/lilbrandonj27/Student-Budget-Tracker.git
cd Student-Budget-Tracker
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python run.py
```
Open http://127.0.0.1:5000. Set a strong unique SECRET_KEY in your environment before deployment.

## Tests and Docker
```bash
pytest -q
docker compose up --build
```

## Deployment
Connect this repository to Render as a Docker web service. Configure SECRET_KEY and DATABASE_URL using a Render PostgreSQL database. Verify the live URL after deployment.

## Documentation
See docs/ for the product definition, persona, scenarios, user stories, architecture, database design, testing plan, demo outline, and report. The downloadable project archive is Student-Budget-Tracker.zip.

## Routes
/auth/register, /auth/login, /auth/logout, /dashboard, /transactions/new, /transactions/<id>/edit, /transactions/<id>/delete, /transactions/export.csv.
