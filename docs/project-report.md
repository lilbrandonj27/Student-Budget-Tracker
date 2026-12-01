# PocketPlan: Student Budget Tracker
**Prepared by:** Brandon Jones  
**Project type:** Individual Cloud-Based Web Application

## 1. Introduction and opportunity
College students often balance irregular income, financial aid refunds, and recurring costs such as books, food, housing, and transportation. A simple budget tracker can help students see spending patterns. PocketPlan addresses this opportunity with a private web application for recording and reviewing personal transactions.

## 2. Product vision (Moore template)
For college students who need a simple way to understand where their money goes, PocketPlan is a student-focused budget tracker that records income and expenses and summarizes monthly spending. Unlike spreadsheets or generic notes, PocketPlan provides a private dashboard, categorized transaction history, and CSV export.

## 3. Persona
Maya is a 20-year-old undergraduate who works part-time and receives occasional financial aid refunds. She tracks food, books, transportation, and personal spending. She uses a phone or laptop and wants an easy tool that keeps her financial records private.

## 4. Scenarios
1. **First-time setup:** Maya registers and records her paycheck as income; the dashboard updates her monthly balance.
2. **Correct a purchase:** Maya records a textbook expense, notices an error, edits the transaction, and sees the corrected total.
3. **Monthly review:** Maya filters transactions by month, reviews category totals, and exports her data as CSV.

## 5. User stories
As a student, I want to: (1) register with my email; (2) log in securely; (3) add income; (4) add categorized expenses; (5) edit a transaction; (6) delete an incorrect record; (7) filter by month; (8) see category totals; (9) export CSV; and (10) keep my data isolated from other accounts.

## 6. Software architecture
The presentation layer uses HTML, CSS, Jinja templates, and JavaScript. The application layer uses Flask blueprints for authentication and budget workflows. The persistence layer uses SQLAlchemy with SQLite locally and PostgreSQL for hosted deployment. Gunicorn serves the application inside Docker. The architecture diagram is in docs/architecture.md.

## 7. Database and API design
User stores an ID, name, unique email, and password hash. Transaction stores its owner, type, amount, category, description, transaction date, and creation timestamp. Routes include registration, login/logout, dashboard, transaction create/edit/delete, and CSV export. Full route details are in docs/architecture.md and schema details in docs/database-design.md.

## 8. Implementation and engineering practices
The repository contains the Flask application, templates, styles, environment example, requirements, Dockerfile, Docker Compose, Render Blueprint, documentation, pytest suite, and GitHub Actions workflow. GitHub stores the source and meaningful commits record implementation and fixes.

## 9. Security
Passwords are stored as Werkzeug hashes. Flask-Login protects authenticated routes. Flask-WTF CSRF protection is enabled for forms. Transaction update and delete operations are scoped to the signed-in user's ID. Production must use a strong secret key, HTTPS, and a persistent managed database.

## 10. Testing and quality
Automated tests cover registration, duplicate account handling, login/logout, transaction create/edit/delete, authenticated CSV export, and cross-account access. GitHub Actions runs the tests on pushes and pull requests. A CI run initially exposed test setup assumptions around an already-authenticated user and a fixed calendar date. These were corrected. The latest GitHub Actions run passed all tests.

## 11. Containerization and deployment
The repository includes a Dockerfile and docker-compose.yml. Render configuration is provided in render.yaml with a web service and PostgreSQL database. The public product URL is pending Render deployment; the service must be deployed and smoke-tested before the final URL can be entered here.

## 12. Challenges
The main challenges were coordinating authentication with CSRF-protected forms, ensuring each student's transactions remain private, and writing stable tests that do not depend on a hard-coded calendar month. Continuous integration helped reveal assumptions not obvious from code inspection.

## 13. Lessons learned
The project demonstrates the value of separating presentation, application, and persistence concerns; using password hashing and ownership-scoped queries; containerizing for repeatable deployment; and using automated tests to catch regressions. CI feedback is useful when tests model realistic user workflows and date boundaries.

## 14. Limitations and future work
The application does not currently connect to bank accounts, send alerts, support recurring transactions, or provide password reset/email verification. Future work includes database migrations, rate limiting, security headers, monitoring, backups, and custom categories.

## 15. Conclusion
PocketPlan provides a practical student budgeting workflow and demonstrates product vision, persona and scenarios, user stories, architecture and database design, implementation, automated testing, GitHub version control, Docker configuration, and cloud deployment preparation.

## Links
- GitHub: https://github.com/lilbrandonj27/Student-Budget-Tracker
- Public product URL: Pending Render deployment.
