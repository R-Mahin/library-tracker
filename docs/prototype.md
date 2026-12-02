# UI Prototype (Text Wireframes)

## 1. Book List with Search Box

```text
+---------------------------------------------------------------+
| Library Tracker | Books | Members | Borrow | Return | Overdue |
+---------------------------------------------------------------+
| Books                                                         |
|                                                               |
| [ Search by title or author...           ] [ Search ]         |
|                                                               |
| +----+--------------------+---------------+----------+------+ |
| | ID | Title              | Author        | ISBN     | Copy | |
| +----+--------------------+---------------+----------+------+ |
| | 1  | Clean Code         | R. Martin     | 978-013  | 3    | |
| | 2  | Python Crash Course| E. Matthes    | 978-159  | 0    | |
| +----+--------------------+---------------+----------+------+ |
+---------------------------------------------------------------+
```

## 2. Add Book Form

```text
+---------------------------------------------------------------+
| Library Tracker | Books | Members | Borrow | Return | Overdue |
+---------------------------------------------------------------+
| Add New Book                                                  |
|                                                               |
| Title:   [                                    ]               |
| Author:  [                                    ]               |
| ISBN:    [                                    ]               |
| Copies:  [ 1                                  ]               |
|                                                               |
| [ Add Book ]                                                  |
+---------------------------------------------------------------+
```

## 3. Borrow Form

```text
+---------------------------------------------------------------+
| Library Tracker | Books | Members | Borrow | Return | Overdue |
+---------------------------------------------------------------+
| Borrow a Book                                                 |
|                                                               |
| Member: [ Select Member (e.g. Ayesha - ayesha@mail.com) v ]   |
| Book:   [ Select Book (e.g. Clean Code - 3 left)        v ]   |
|                                                               |
| [ Borrow Book ]                                               |
|                                                               |
| Status: Book borrowed successfully! Due date: 2026-12-16      |
+---------------------------------------------------------------+
```

## 4. Overdue Report

```text
+---------------------------------------------------------------+
| Library Tracker | Books | Members | Borrow | Return | Overdue |
+---------------------------------------------------------------+
| Overdue Borrowings Report                                     |
|                                                               |
| +----+------------+------------+------------+---------------+ |
| | ID | Book       | Member     | Due Date   | Days Overdue  | |
| +----+------------+------------+------------+---------------+ |
| | 4  | Clean Code | Rahim      | 2026-11-10 | 5             | |
| +----+------------+------------+------------+---------------+ |
+---------------------------------------------------------------+
```
