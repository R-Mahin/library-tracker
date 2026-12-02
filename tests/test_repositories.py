from app.db import get_connection, init_db
from app.models import Book, Borrowing, Member
from app.repositories import BookRepository, BorrowingRepository, MemberRepository


# Helper to create an initialized in-memory SQLite connection
def make_db():
    conn = get_connection(":memory:")
    init_db(conn)
    return conn


def test_book_repository_add_get_and_search():
    conn = make_db()
    repo = BookRepository(conn)
    saved = repo.add(Book(id=None, title="Clean Code", author="Robert Martin", isbn="978-013", copies=2))

    assert saved.id == 1
    assert repo.get(1).title == "Clean Code"
    assert len(repo.search("Clean")) == 1
    assert len(repo.search("Martin")) == 1
    assert repo.search("Unknown") == []


def test_book_repository_update_and_list():
    conn = make_db()
    repo = BookRepository(conn)
    book = repo.add(Book(id=None, title="Dune", author="Herbert", isbn="111", copies=3))
    book.copies = 2
    repo.update(book)

    all_books = repo.list_all()
    assert len(all_books) == 1
    assert all_books[0].copies == 2


def test_member_and_borrowing_repositories():
    conn = make_db()
    member_repo = MemberRepository(conn)
    borrowing_repo = BorrowingRepository(conn)

    m = member_repo.add(Member(id=None, name="Rahim", email="rahim@mail.com"))
    assert len(member_repo.list_all()) == 1
    assert member_repo.get(m.id).name == "Rahim"

    b = borrowing_repo.add(
        Borrowing(id=None, book_id=1, member_id=m.id, borrow_date="2026-01-01", due_date="2026-01-15")
    )
    assert len(borrowing_repo.list_active()) == 1
    assert len(borrowing_repo.list_overdue("2026-01-20")) == 1
    assert borrowing_repo.list_overdue("2026-01-10") == []

    b.return_date = "2026-01-16"
    b.fine = 2
    borrowing_repo.update(b)
    assert borrowing_repo.list_active() == []
