from flasgger import Swagger
from flask import Flask, redirect, url_for
from app.db import get_connection, init_db
from app.fines import get_fine_strategy
from app.repositories import BookRepository, BorrowingRepository, MemberRepository
from app.routes_books import books_bp
from app.routes_borrow import borrow_bp
from app.routes_members import members_bp
from app.routes_reports import reports_bp
from app.service import LibraryService


# Application factory that wires database, repositories, service, and blueprints
def create_app(db_path: str = "library.db", fine_strategy_name: str = "per_day") -> Flask:
    """Create and configure the Library Tracker Flask application."""
    app = Flask(__name__)
    app.secret_key = "library-tracker-dev"

    conn = get_connection(db_path)
    init_db(conn)

    book_repo = BookRepository(conn)
    member_repo = MemberRepository(conn)
    borrowing_repo = BorrowingRepository(conn)
    fine_strategy = get_fine_strategy(fine_strategy_name)
    service = LibraryService(book_repo, member_repo, borrowing_repo, fine_strategy)

    app.config["BOOK_REPO"] = book_repo
    app.config["MEMBER_REPO"] = member_repo
    app.config["BORROWING_REPO"] = borrowing_repo
    app.config["LIBRARY_SERVICE"] = service

    app.register_blueprint(books_bp)
    app.register_blueprint(members_bp)
    app.register_blueprint(borrow_bp)
    app.register_blueprint(reports_bp)
    Swagger(app)

    @app.route("/")
    def home():
        """Redirect home page to books list.
        ---
        responses:
          302:
            description: Redirect to /books
        """
        return redirect(url_for("books.list_books"))

    return app
