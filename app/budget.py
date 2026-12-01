import csv
from io import StringIO
from datetime import date
from decimal import Decimal, InvalidOperation
from flask import Blueprint, render_template, request, redirect, url_for, flash, Response, abort
from flask_login import login_required, current_user
from sqlalchemy import func
from app import db
from app.models import Transaction

budget_bp = Blueprint("budget", __name__)

@budget_bp.get("/dashboard")
@login_required
def dashboard():
    month = request.args.get("month", date.today().strftime("%Y-%m"))
    try:
        start = date.fromisoformat(month + "-01")
    except ValueError:
        start = date.today().replace(day=1)
        month = start.strftime("%Y-%m")
    end = date(start.year + (start.month == 12), start.month % 12 + 1, 1)
    rows = Transaction.query.filter(Transaction.user_id == current_user.id, Transaction.occurred_on >= start, Transaction.occurred_on < end).order_by(Transaction.occurred_on.desc()).all()
    income = sum((Decimal(str(t.amount)) for t in rows if t.kind == "income"), Decimal("0"))
    expenses = sum((Decimal(str(t.amount)) for t in rows if t.kind == "expense"), Decimal("0"))
    by_category = {}
    for t in rows:
        if t.kind == "expense":
            by_category[t.category] = by_category.get(t.category, Decimal("0")) + Decimal(str(t.amount))
    return render_template("budget/dashboard.html", transactions=rows, month=month, income=income, expenses=expenses, balance=income-expenses, by_category=by_category)

def save_form(transaction=None):
    if request.method == "POST":
        try:
            amount = Decimal(request.form.get("amount", "0"))
            kind = request.form.get("kind", "")
            occurred = date.fromisoformat(request.form.get("occurred_on", ""))
            category = request.form.get("category", "").strip()
            if amount <= 0 or amount > Decimal("99999999.99") or kind not in ("income", "expense") or not category:
                raise ValueError()
        except (InvalidOperation, ValueError):
            flash("Enter a valid positive amount, date, type, and category.", "error")
            return None
        if transaction is None:
            transaction = Transaction(user_id=current_user.id)
            db.session.add(transaction)
        transaction.kind, transaction.amount = kind, amount
        transaction.occurred_on, transaction.category = occurred, category
        transaction.description = request.form.get("description", "").strip()[:200]
        db.session.commit()
        return transaction
    return transaction

@budget_bp.route("/transactions/new", methods=["GET", "POST"])
@login_required
def new_transaction():
    if request.method == "POST":
        if save_form():
            flash("Transaction added.", "success")
            return redirect(url_for("budget.dashboard"))
    return render_template("budget/transaction_form.html", transaction=None)

@budget_bp.route("/transactions/<int:transaction_id>/edit", methods=["GET", "POST"])
@login_required
def edit_transaction(transaction_id):
    item = Transaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    if request.method == "POST":
        if save_form(item):
            flash("Transaction updated.", "success")
            return redirect(url_for("budget.dashboard"))
    return render_template("budget/transaction_form.html", transaction=item)

@budget_bp.post("/transactions/<int:transaction_id>/delete")
@login_required
def delete_transaction(transaction_id):
    item = Transaction.query.filter_by(id=transaction_id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash("Transaction deleted.", "success")
    return redirect(url_for("budget.dashboard"))

@budget_bp.get("/transactions/export.csv")
@login_required
def export_csv():
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Date", "Type", "Category", "Description", "Amount"])
    for t in Transaction.query.filter_by(user_id=current_user.id).order_by(Transaction.occurred_on.desc()):
        writer.writerow([t.occurred_on.isoformat(), t.kind, t.category, t.description, str(t.amount)])
    return Response(output.getvalue(), mimetype="text/csv", headers={"Content-Disposition": "attachment; filename=transactions.csv"})
