# Database Design

The application uses a local SQLite database named `library.db`. The database file is created automatically when `login.py` starts.

## Tables

### `Users`

| Column | Purpose |
|---|---|
| `user_id` | Primary key |
| `username` | Unique login name |
| `password` | SHA-256 password hash in this version |
| `role` | `Admin` or `Librarian` |

### `Books`

| Column | Purpose |
|---|---|
| `book_id` | Primary key |
| `title` | Book title |
| `author` | Author name |
| `category` | Book category |
| `total_copies` | Total copies owned |
| `available_copies` | Copies currently available |

### `Members`

| Column | Purpose |
|---|---|
| `member_id` | Primary key |
| `name` | Member name |
| `phone` | 10-digit phone string checked by the UI |
| `email` | Unique email address |
| `join_date` | Registration date |

### `Issues`

| Column | Purpose |
|---|---|
| `issue_id` | Primary key |
| `book_id` | Foreign key referencing `Books.book_id` |
| `member_id` | Foreign key referencing `Members.member_id` |
| `issue_date` | Date of issue |
| `due_date` | Due date, set to issue date plus 7 days |
| `return_date` | Empty while the issue is active |
| `fine` | Fine recorded on return |

## Relationships

- One book can appear in many issue records over time.
- One member can appear in many issue records over time.
- Each issue record refers to one book and one member.
- The `Issues` table resolves the many-to-many relationship between books and members over time.

## Integrity rules

The schema uses primary keys, foreign keys, `NOT NULL`, `UNIQUE`, and `CHECK` constraints. Connections enable SQLite foreign-key enforcement with `PRAGMA foreign_keys = ON`.

SQL statements in `database.py` use placeholders for values.

## Password storage warning

This version hashes passwords with plain SHA-256 and does not use a salt. The resulting hash is not plaintext, but this method is not suitable for production password storage. A future version should use a password-hashing scheme such as PBKDF2 with a unique salt and an appropriate work factor.
