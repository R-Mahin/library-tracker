from flask import Blueprint, current_app, redirect, render_template, request, url_for
from app.models import Book

books_bp = Blueprint("books", __name__)


# List all books or add a new book (FR1)
@books_bp.route("/books", methods=["GET", "POST"])
def list_books():
    """Handle GET to list books and POST to add a new book."""
    book_repo = current_app.config["BOOK_REPO"]
    if request.method == "POST":
        title = request.form["title"].strip()
        author = request.form["author"].strip()
        isbn = request.form["isbn"].strip()
        copies = int(request.form.get("copies", 1))
        book_repo.add(Book(id=None, title=title, author=author, isbn=isbn, copies=copies))
        return redirect(url_for("books.list_books"))

    books = book_repo.list_all()
    return render_template("books.html", books=books)
