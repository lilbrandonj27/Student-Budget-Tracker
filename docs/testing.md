# Testing plan

## Automated coverage planned
- Registration and duplicate email handling
- Login and logout
- Transaction create, edit, and delete
- Authentication requirement for CSV export
- Prevention of cross-account transaction access

## Run
```bash
pip install -r requirements.txt
pytest -q
```

## Manual acceptance test
1. Register two accounts.
2. Add income and expense records to the first account.
3. Confirm monthly totals and category summaries.
4. Edit a transaction and verify its new amount.
5. Delete a transaction and confirm it disappears.
6. Export CSV and confirm only that user's data appears.
7. Sign into the second account and confirm the first account's data is hidden.
8. Repeat the workflow in Docker and on the deployed service.

**Status:** Test files are being added; run the suite locally or in CI before treating test execution as passed.
