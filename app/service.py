from datetime import date, timedelta
from typing import Optional
from app.fines import FineStrategy, PerDayFine
from app.models import Borrowing


# Facade coordinating repositories and fine calculation for library operations
class LibraryService:
    def __init__(
        self,
        book_repo,
        member_repo,
        borrowing_repo,
        fine_strategy: Optional[FineStrategy] = None,
    ) -> None:
        """Initialize service with repositories and a fine strategy."""
        self.book_repo = book_repo
        self.member_repo = member_repo
        self.borrowing_repo = borrowing_repo
        self.fine_strategy = fine_strategy or PerDayFine()

    def borrow_book(
        self, member_id: int, book_id: int, borrow_date: Optional[str] = None
    ) -> Borrowing:
        """Borrow one copy of a book for a member with a 14-day loan period."""
        book = self.book_repo.get(book_id)
        if book is None:
            raise ValueError("Book not found")
        member = self.member_repo.get(member_id)
        if member is None:
            raise ValueError("Member not found")
        if book.copies <= 0:
            raise ValueError("No copies available")

        book.copies -= 1
        self.book_repo.update(book)

        start = date.fromisoformat(borrow_date) if borrow_date else date.today()
        due = start + timedelta(days=14)
        borrowing = Borrowing(
            id=None,
            book_id=book_id,
            member_id=member_id,
            borrow_date=start.isoformat(),
            due_date=due.isoformat(),
        )
        return self.borrowing_repo.add(borrowing)

    def return_book(
        self, borrowing_id: int, return_date: Optional[str] = None
    ) -> int:
        """Return a borrowed book, restore copy count, and return the fine."""
        borrowing = self.borrowing_repo.get(borrowing_id)
        if borrowing is None:
            raise ValueError("Borrowing not found")
        if borrowing.return_date is not None:
            raise ValueError("Book already returned")

        returned = date.fromisoformat(return_date) if return_date else date.today()
        due = date.fromisoformat(borrowing.due_date)
        days_late = (returned - due).days
        fine = self.fine_strategy.calculate(days_late)

        borrowing.return_date = returned.isoformat()
        borrowing.fine = fine
        self.borrowing_repo.update(borrowing)

        book = self.book_repo.get(borrowing.book_id)
        if book is not None:
            book.copies += 1
            self.book_repo.update(book)

        return fine
