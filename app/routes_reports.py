from datetime import date
from flask import Blueprint, current_app, render_template, request

reports_bp = Blueprint("reports", __name__)


# Search books by title or author (FR5)
@reports_bp.route("/search", methods=["GET"])
def search_books():
    """Handle GET /search?q= to find books matching title or author."""
    book_repo = current_app.config["BOOK_REPO"]
    query = request.args.get("q", "").strip()
    books = book_repo.search(query) if query else book_repo.list_all()
    return render_template("search.html", books=books, query=query)


# List overdue borrowings past their due date (FR6)
@reports_bp.route("/overdue", methods=["GET"])
def overdue_report():
    """Handle GET /overdue to display borrowings past their due date."""
    borrowing_repo = current_app.config["BORROWING_REPO"]
    today = request.args.get("today") or date.today().isoformat()
    overdue = borrowing_repo.list_overdue(today)
    return render_template("overdue.html", overdue=overdue, today=today)
