import sqlite3
from typing import List, Optional
from app.models import Book, Borrowing, Member


# Repository for CRUD and search operations on books
class BookRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def add(self, book: Book) -> Book:
        """Insert a new book and return it with its assigned id."""
        cur = self.conn.execute(
            "INSERT INTO books (title, author, isbn, copies) VALUES (?, ?, ?, ?)",
            (book.title, book.author, book.isbn, book.copies),
        )
        self.conn.commit()
        book.id = cur.lastrowid
        return book

    def get(self, book_id: int) -> Optional[Book]:
        """Fetch a single book by id, or None if not found."""
        row = self.conn.execute("SELECT * FROM books WHERE id = ?", (book_id,)).fetchone()
        return Book(**dict(row)) if row else None

    def list_all(self) -> List[Book]:
        """Return all books ordered by id."""
        rows = self.conn.execute("SELECT * FROM books ORDER BY id").fetchall()
        return [Book(**dict(r)) for r in rows]

    def update(self, book: Book) -> None:
        """Update an existing book's fields."""
        self.conn.execute(
            "UPDATE books SET title=?, author=?, isbn=?, copies=? WHERE id=?",
            (book.title, book.author, book.isbn, book.copies, book.id),
        )
        self.conn.commit()

    def search(self, query: str) -> List[Book]:
        """Find books whose title or author matches the query substring."""
        like = f"%{query}%"
        rows = self.conn.execute(
            "SELECT * FROM books WHERE title LIKE ? OR author LIKE ? ORDER BY id",
            (like, like),
        ).fetchall()
        return [Book(**dict(r)) for r in rows]


# Repository for CRUD operations on library members
class MemberRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def add(self, member: Member) -> Member:
        """Insert a new member and return it with its assigned id."""
        cur = self.conn.execute(
            "INSERT INTO members (name, email) VALUES (?, ?)",
            (member.name, member.email),
        )
        self.conn.commit()
        member.id = cur.lastrowid
        return member

    def get(self, member_id: int) -> Optional[Member]:
        """Fetch a single member by id, or None if not found."""
        row = self.conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()
        return Member(**dict(row)) if row else None

    def list_all(self) -> List[Member]:
        """Return all registered members ordered by id."""
        rows = self.conn.execute("SELECT * FROM members ORDER BY id").fetchall()
        return [Member(**dict(r)) for r in rows]


# Repository for borrowing records and overdue queries
class BorrowingRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def add(self, borrowing: Borrowing) -> Borrowing:
        """Insert a new borrowing record and return it with its assigned id."""
        cur = self.conn.execute(
            "INSERT INTO borrowings (book_id, member_id, borrow_date, due_date, return_date, fine) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (
                borrowing.book_id,
                borrowing.member_id,
                borrowing.borrow_date,
                borrowing.due_date,
                borrowing.return_date,
                borrowing.fine,
            ),
        )
        self.conn.commit()
        borrowing.id = cur.lastrowid
        return borrowing

    def get(self, borrowing_id: int) -> Optional[Borrowing]:
        """Fetch a single borrowing record by id."""
        row = self.conn.execute(
            "SELECT * FROM borrowings WHERE id = ?", (borrowing_id,)
        ).fetchone()
        return Borrowing(**dict(row)) if row else None

    def update(self, borrowing: Borrowing) -> None:
        """Update return_date and fine on a borrowing record."""
        self.conn.execute(
            "UPDATE borrowings SET return_date=?, fine=? WHERE id=?",
            (borrowing.return_date, borrowing.fine, borrowing.id),
        )
        self.conn.commit()

    def list_active(self) -> List[Borrowing]:
        """Return all unreturned borrowings."""
        rows = self.conn.execute(
            "SELECT * FROM borrowings WHERE return_date IS NULL ORDER BY id"
        ).fetchall()
        return [Borrowing(**dict(r)) for r in rows]

    def list_overdue(self, today: str) -> List[Borrowing]:
        """Return unreturned borrowings whose due_date is earlier than today."""
        rows = self.conn.execute(
            "SELECT * FROM borrowings WHERE return_date IS NULL AND due_date < ? ORDER BY due_date",
            (today,),
        ).fetchall()
        return [Borrowing(**dict(r)) for r in rows]
