from dataclasses import dataclass
from typing import Optional


# Data model representing a book in the library catalog
@dataclass
class Book:
    id: Optional[int]
    title: str
    author: str
    isbn: str
    copies: int


# Data model representing a registered library member
@dataclass
class Member:
    id: Optional[int]
    name: str
    email: str


# Data model representing a book borrowing record
@dataclass
class Borrowing:
    id: Optional[int]
    book_id: int
    member_id: int
    borrow_date: str
    due_date: str
    return_date: Optional[str] = None
    fine: int = 0
