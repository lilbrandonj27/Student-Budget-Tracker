# User stories and scenarios

## Persona: Maya, the working student
Maya is a 20-year-old undergraduate who works part-time and receives occasional financial aid refunds. She has recurring costs for food, transportation, books, and rent. She wants to know whether she can afford a purchase without maintaining a complicated spreadsheet. She uses a phone or laptop and expects her records to remain private.

## Scenarios
1. **First-time setup:** Maya opens PocketPlan, creates an account, and lands on her dashboard. She adds her paycheck as income and sees the updated monthly balance.
2. **Track spending:** After buying a textbook, Maya records the cost under Books. Later she notices the amount was wrong, edits it, and sees the revised expense total.
3. **Review and export:** At month end, Maya filters the dashboard to that month, checks category totals, and downloads a CSV.

## User stories
1. As a student, I want to register with my email so that I can keep a personal budget.
2. As a returning student, I want to log in securely so that only I can access my transactions.
3. As a student, I want to add income so that paychecks and refunds are included in my balance.
4. As a student, I want to add expenses with categories so that I can understand my spending.
5. As a student, I want to edit a transaction so that I can correct mistakes.
6. As a student, I want to delete a transaction so that incorrect records can be removed.
7. As a student, I want to filter by month so that I can review a specific period.
8. As a student, I want category totals so that I can identify where money goes.
9. As a student, I want to export a CSV so that I can keep or analyze my records elsewhere.
10. As a student, I want my data isolated from other accounts so that my financial information stays private.

## Acceptance criteria
Passwords are stored as hashes; private routes require login; transaction amount must be positive; users can modify only their own transactions; CSV export contains only the signed-in user's data.
