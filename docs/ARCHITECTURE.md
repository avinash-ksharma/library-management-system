# Application Architecture

## High-level design

The application is divided into three logical layers:

```mermaid
flowchart TD
    A[Login and Tkinter screens] --> B[database.py]
    B --> C[Python sqlite3 module]
    C --> D[(library.db)]
```

The Tkinter screens form the presentation layer. They collect input and display rows, status messages, and summary information.

`database.py` contains database access and the main application rules. It performs SQL queries, validates issue/return conditions, calculates due dates and fines, and updates available stock.

`library.db` is the local SQLite database file.

## Python modules

| File | Responsibility |
|---|---|
| `login.py` | Login form and credential check |
| `dashboard.py` | Main menu, summary figures, and navigation |
| `books.py` | Add, list, and Admin-delete book records |
| `members.py` | Register, list, and Admin-delete member records |
| `issue_return.py` | Issue and return books |
| `reports.py` | Summary and issue/fine history for Admin |
| `database.py` | Database connection, schema initialization, SQL, and business rules |

## Main issue workflow

```mermaid
flowchart TD
    A[Enter Book ID and Member ID] --> B{Both IDs valid?}
    B -- No --> X[Show validation error]
    B -- Yes --> C{Member exists?}
    C -- No --> Y[Show member error]
    C -- Yes --> D{Book exists and has stock?}
    D -- No --> Z[Show book or stock error]
    D -- Yes --> E{Same book already active for member?}
    E -- Yes --> W[Reject duplicate active issue]
    E -- No --> F[Create issue record]
    F --> G[Set due date to issue date + 7 days]
    G --> H[Decrease available copies by 1]
    H --> I[Commit transaction]
```

## Main return workflow

The application retrieves the active issue, compares the current date with the due date, calculates `days_late * 5` when late, records the return date and fine, and increases available copies by one.

## Role permissions

| Operation | Librarian | Admin |
|---|---:|---:|
| Login and view dashboard | Yes | Yes |
| Add and view books | Yes | Yes |
| Register and view members | Yes | Yes |
| Issue and return books | Yes | Yes |
| Delete books and members | No | Yes |
| View reports and issue history | No | Yes |

The role checks are implemented in the desktop application's screen logic. This is a small local academic application, not a hardened authorization system.
