from datetime import date
from flask import Blueprint, current_app, render_template, request

reports_bp = Blueprint("reports", __name__)


# Search books by title or author (FR5)
@reports_bp.route("/search", methods=["GET"])
def search_books():
    """Search books by title or author.
    ---
    parameters:
      - name: q
        in: query
        type: string
        required: false
        description: Substring to match against book title or author
    responses:
      200:
        description: HTML page showing matching books
    """
    book_repo = current_app.config["BOOK_REPO"]
    query = request.args.get("q", "").strip()
    books = book_repo.search(query) if query else book_repo.list_all()
    return render_template("search.html", books=books, query=query)


# List overdue borrowings past their due date (FR6)
@reports_bp.route("/overdue", methods=["GET"])
def overdue_report():
    """List borrowings that are past their due date and not yet returned.
    ---
    parameters:
      - name: today
        in: query
        type: string
        required: false
        description: Optional ISO reference date (YYYY-MM-DD)
    responses:
      200:
        description: HTML overdue borrowings report
    """
    borrowing_repo = current_app.config["BORROWING_REPO"]
    today = request.args.get("today") or date.today().isoformat()
    overdue = borrowing_repo.list_overdue(today)
    return render_template("overdue.html", overdue=overdue, today=today)
