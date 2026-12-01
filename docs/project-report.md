# PocketPlan: Student Budget Tracker
**Prepared by:** Brandon Jones  
**Project type:** Individual Cloud-Based Web Application

## 1. Product vision
For college students who need a simple way to understand where their money goes, PocketPlan is a student-focused budget tracker that records income and expenses and summarizes monthly spending. It offers a private dashboard, transaction management, category summaries, and CSV export.

## 2. Persona and scenarios
Maya is a 20-year-old undergraduate with part-time employment and irregular financial aid. She tracks food, books, transportation, and personal spending. She registers and records a paycheck, logs a textbook purchase and corrects its amount, then reviews monthly categories and exports her records.

## 3. User stories
The system supports registration, login, adding income and expenses, editing and deleting transactions, monthly filtering, category totals, CSV export, and per-user data isolation. The complete stories and acceptance criteria are in docs/user-stories.md.

## 4. Architecture
The presentation layer uses responsive HTML, CSS, and Jinja templates. The application layer uses Flask blueprints for authentication and budget workflows. The persistence layer uses SQLAlchemy with SQLite locally and PostgreSQL for hosted deployment. Gunicorn serves the application inside Docker.

## 5. Data design
User stores an ID, name, unique email, and password hash. Transaction stores its owner, type, amount, category, description, transaction date, and creation timestamp. One user owns many transactions. Ownership-scoped queries prevent one account from modifying another account's records.

## 6. Security
Passwords are hashed with Werkzeug. Flask-Login protects authenticated routes. Flask-WTF CSRF protection is enabled for forms. Transaction update and delete operations require the current user's ID. Production requires a strong SECRET_KEY, HTTPS, and a persistent database.

## 7. Implementation
The application provides registration, login, dashboard summaries, transaction create/read/update/delete, monthly filtering, category totals, and CSV export. Docker and Render configuration are included.

## 8. Testing and evaluation
A pytest test suite and manual acceptance plan are included in the repository. Test execution must be performed in the target environment before claiming that all tests pass. The live service must also be smoke-tested after deployment.

## 9. Deployment
The Dockerfile installs dependencies and runs Gunicorn. Render deployment uses a Docker web service and PostgreSQL connection configured through DATABASE_URL. SECRET_KEY must be configured as a secret environment variable.

## 10. Limitations and future work
The current version does not connect to banks, schedule recurring transactions, send alerts, or provide password reset/email verification. Future work includes database migrations, rate limiting, security headers, monitoring, backups, and custom categories.

## 11. Conclusion
PocketPlan demonstrates a Flask application with user authentication, transaction records, dashboard summaries, and containerization. It addresses a practical student budgeting need and provides a foundation for future improvements.
