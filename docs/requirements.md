# Requirements Specification

## Functional Requirements

- **FR1 (Books Module):** Add and list books with `title`, `author`, `isbn`, and `copies`.
- **FR2 (Members Module):** Register and list library members with `name` and `email`.
- **FR3 (Borrow Module):** Borrow a book so a member borrows one copy; the operation fails if no copies are left (`copies == 0`).
- **FR4 (Return Module):** Return a borrowed book and calculate the late fee at 2 taka per day late past a 14-day loan period.
- **FR5 (Search Module):** Search books by `title` or `author`.
- **FR6 (Overdue Report Module):** Display an overdue report listing borrowings that are past their due date and not yet returned.

## Non-Functional Requirements

- **NFR1 (Persistence):** Data persists across application restarts using SQLite (`library.db`).
- **NFR2 (Test Coverage):** Application code is covered by automated tests with at least 80% coverage.
- **NFR3 (Ease of Execution):** The application starts and runs with a single command (`python run.py`).
- **NFR4 (Modularity):** New features can be added cleanly by adding a new module file without rewriting existing modules.

## User Stories

1. As a librarian, I want to add new books with their title, author, ISBN, and copy count so that the library catalog stays up to date.
2. As a librarian, I want to register library members with their name and email so that I can track who borrows books.
3. As a librarian, I want to record when a member borrows a book so that available copies are updated automatically.
4. As a librarian, I want the system to calculate late fees when a book is returned after 14 days so that overdue fines are applied fairly.
5. As a librarian, I want to search books by title or author so that I can quickly find books for members.
6. As a librarian, I want to view a list of overdue borrowings so that I can follow up with members who have not returned books on time.

## Use Cases

### Use Case 1: Borrow a Book

| Field | Description |
| :--- | :--- |
| **Actor** | Librarian |
| **Precondition** | Book and member exist in the database; book has at least 1 available copy. |
| **Main Flow** | 1. Librarian selects a member and a book.<br>2. System checks `copies > 0`.<br>3. System decreases book `copies` by 1 and records borrowing with `borrow_date` and `due_date` (+14 days). |
| **Alternate Flow** | If `copies == 0`, system rejects the request and displays an error message. |
| **Postcondition** | Borrowing record is saved and available copies are decremented by 1. |

### Use Case 2: Return a Book

| Field | Description |
| :--- | :--- |
| **Actor** | Librarian |
| **Precondition** | An active (unreturned) borrowing record exists. |
| **Main Flow** | 1. Librarian selects the borrowing record and submits the return.<br>2. System computes days late past the 14-day due date.<br>3. System calculates fine (`days_late * 2` taka, or `0` if on time).<br>4. System marks the borrowing as returned and increases book `copies` by 1. |
| **Alternate Flow** | If the borrowing is already returned or invalid, system displays an error message. |
| **Postcondition** | Borrowing is marked returned, book copy count is restored, and fine amount is shown. |
