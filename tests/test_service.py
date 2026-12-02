from unittest.mock import Mock
import pytest
from app.fines import PerDayFine
from app.models import Book, Borrowing, Member
from app.service import LibraryService


# Helper to build a LibraryService with mocked repositories
def make_service():
    book_repo = Mock()
    member_repo = Mock()
    borrowing_repo = Mock()
    service = LibraryService(book_repo, member_repo, borrowing_repo, PerDayFine())
    return service, book_repo, member_repo, borrowing_repo


# Verify borrow_book fails when no copies remain
def test_borrow_book_fails_when_no_copies():
    service, book_repo, member_repo, _ = make_service()
    book_repo.get.return_value = Book(id=1, title="Dune", author="Herbert", isbn="111", copies=0)
    member_repo.get.return_value = Member(id=1, name="Ayesha", email="a@test.com")

    with pytest.raises(ValueError, match="No copies"):
        service.borrow_book(member_id=1, book_id=1, borrow_date="2026-01-01")


# Verify borrow_book decrements book copies by 1 and saves borrowing
def test_borrow_book_decreases_copies():
    service, book_repo, member_repo, borrowing_repo = make_service()
    book = Book(id=1, title="Dune", author="Herbert", isbn="111", copies=3)
    book_repo.get.return_value = book
    member_repo.get.return_value = Member(id=1, name="Ayesha", email="a@test.com")
    borrowing_repo.add.side_effect = lambda b: b

    borrowing = service.borrow_book(member_id=1, book_id=1, borrow_date="2026-01-01")

    assert book.copies == 2
    assert borrowing.due_date == "2026-01-15"
    book_repo.update.assert_called_once_with(book)
    borrowing_repo.add.assert_called_once()


# Verify return_book returns 0 within 14 days and 2 taka/day after 14 days
def test_return_book_on_time_has_zero_fine():
    service, book_repo, _, borrowing_repo = make_service()
    book = Book(id=1, title="Dune", author="Herbert", isbn="111", copies=1)
    borrowing = Borrowing(
        id=10, book_id=1, member_id=1, borrow_date="2026-01-01", due_date="2026-01-15"
    )
    borrowing_repo.get.return_value = borrowing
    book_repo.get.return_value = book

    fine = service.return_book(borrowing_id=10, return_date="2026-01-15")

    assert fine == 0
    assert book.copies == 2


def test_return_book_late_returns_fine():
    service, book_repo, _, borrowing_repo = make_service()
    book = Book(id=1, title="Dune", author="Herbert", isbn="111", copies=1)
    borrowing = Borrowing(
        id=10, book_id=1, member_id=1, borrow_date="2026-01-01", due_date="2026-01-15"
    )
    borrowing_repo.get.return_value = borrowing
    book_repo.get.return_value = book

    fine = service.return_book(borrowing_id=10, return_date="2026-01-18")

    assert fine == 6
    assert borrowing.fine == 6
    assert book.copies == 2
    borrowing_repo.update.assert_called_once_with(borrowing)
