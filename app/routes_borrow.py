from flask import Blueprint, current_app, flash, redirect, render_template, request, url_for

borrow_bp = Blueprint("borrow", __name__)


# Borrow a book for a member (FR3)
@borrow_bp.route("/borrow", methods=["GET", "POST"])
def borrow_book():
    """Handle GET to show borrow form and POST to borrow one book copy."""
    service = current_app.config["LIBRARY_SERVICE"]
    book_repo = current_app.config["BOOK_REPO"]
    member_repo = current_app.config["MEMBER_REPO"]

    if request.method == "POST":
        member_id = int(request.form["member_id"])
        book_id = int(request.form["book_id"])
        borrow_date = request.form.get("borrow_date") or None
        try:
            borrowing = service.borrow_book(member_id, book_id, borrow_date=borrow_date)
            flash(f"Book borrowed! Due date: {borrowing.due_date}")
        except ValueError as exc:
            flash(str(exc))
        return redirect(url_for("borrow.borrow_book"))

    return render_template(
        "borrow.html",
        books=book_repo.list_all(),
        members=member_repo.list_all(),
    )


# Return a borrowed book and calculate late fee (FR4)
@borrow_bp.route("/return", methods=["GET", "POST"])
def return_book():
    """Handle GET to show active borrowings and POST to return a book."""
    service = current_app.config["LIBRARY_SERVICE"]
    borrowing_repo = current_app.config["BORROWING_REPO"]

    if request.method == "POST":
        borrowing_id = int(request.form["borrowing_id"])
        return_date = request.form.get("return_date") or None
        try:
            fine = service.return_book(borrowing_id, return_date=return_date)
            flash(f"Book returned! Late fee: {fine} taka")
        except ValueError as exc:
            flash(str(exc))
        return redirect(url_for("borrow.return_book"))

    active = borrowing_repo.list_active()
    return render_template("return.html", borrowings=active)
