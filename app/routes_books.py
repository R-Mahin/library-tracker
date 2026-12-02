from flask import Blueprint, current_app, redirect, render_template, request, url_for
from app.models import Book

books_bp = Blueprint("books", __name__)


# List all books or add a new book (FR1)
@books_bp.route("/books", methods=["GET", "POST"])
def list_books():
    """List all books or add a new book.
    ---
    parameters:
      - name: title
        in: formData
        type: string
        required: false
        description: Book title (required on POST)
      - name: author
        in: formData
        type: string
        required: false
        description: Book author (required on POST)
      - name: isbn
        in: formData
        type: string
        required: false
        description: Book ISBN (required on POST)
      - name: copies
        in: formData
        type: integer
        required: false
        description: Number of copies (required on POST)
    responses:
      200:
        description: HTML page listing all books
      302:
        description: Redirect to /books after adding a book
    """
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
