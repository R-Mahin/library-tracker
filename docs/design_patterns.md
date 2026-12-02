# Design Patterns & UML Class Diagram

## UML Class Diagram

```mermaid
classDiagram
    class Book {
        +int id
        +str title
        +str author
        +str isbn
        +int copies
    }

    class Member {
        +int id
        +str name
        +str email
    }

    class Borrowing {
        +int id
        +int book_id
        +int member_id
        +str borrow_date
        +str due_date
        +str return_date
        +int fine
    }

    class FineStrategy {
        <<interface>>
        +calculate(days_late: int) int
    }

    class NoFine {
        +calculate(days_late: int) int
    }

    class PerDayFine {
        +int rate
        +calculate(days_late: int) int
    }

    class FineFactory {
        <<module>>
        +get_fine_strategy(name: str) FineStrategy
    }

    class BookRepository {
        +add(book) Book
        +get(book_id) Book
        +list_all() list
        +update(book) None
        +search(query) list
    }

    class MemberRepository {
        +add(member) Member
        +get(member_id) Member
        +list_all() list
    }

    class BorrowingRepository {
        +add(borrowing) Borrowing
        +get(borrowing_id) Borrowing
        +update(borrowing) None
        +list_overdue(today) list
    }

    class LibraryService {
        -BookRepository book_repo
        -MemberRepository member_repo
        -BorrowingRepository borrowing_repo
        -FineStrategy fine_strategy
        +borrow_book(member_id, book_id, borrow_date) Borrowing
        +return_book(borrowing_id, return_date) int
    }

    FineStrategy <|.. NoFine
    FineStrategy <|.. PerDayFine
    FineFactory ..> FineStrategy : creates
    LibraryService --> BookRepository : uses
    LibraryService --> MemberRepository : uses
    LibraryService --> BorrowingRepository : uses
    LibraryService --> FineStrategy : uses
    BookRepository ..> Book : manages
    MemberRepository ..> Member : manages
    BorrowingRepository ..> Borrowing : manages
```

## Design Patterns Used

### 1. Strategy (Behavioral)
- **Where it appears in the code:** `FineStrategy`, `NoFine`, and `PerDayFine` in `app/fines.py`, injected into `LibraryService` in `app/service.py`.
- **Problem it solves:** Fine calculation rules may change (for example, switching from per-day fines to no fines during an amnesty period) without editing the book return logic.
- **Rejected alternative:** Writing a big `if/else` block inside the return function—rejected because adding or changing a fine rule would force us to modify and re-test the core return workflow every time.

### 2. Factory Method (Creational)
- **Where it appears in the code:** `get_fine_strategy(name)` in `app/fines.py`.
- **Problem it solves:** Returns the matching `FineStrategy` instance from a simple configuration string (`"per_day"` or `"none"`) so the caller does not need to know the concrete class names.
- **Rejected alternative:** Instantiating `PerDayFine()` or `NoFine()` directly in each Flask route—rejected because it couples routes to concrete strategy classes and duplicates selection logic.

### 3. Facade (Structural)
- **Where it appears in the code:** `LibraryService` in `app/service.py`.
- **Problem it solves:** Hides the three repositories (`BookRepository`, `MemberRepository`, `BorrowingRepository`) and fine calculation behind simple methods like `borrow_book` and `return_book`, keeping Flask routes thin and easy to read.
- **Rejected alternative:** Letting Flask routes talk to SQLite or the repositories directly—rejected because business rules like copy-count checks and late-fee math would be scattered across HTTP handlers.
