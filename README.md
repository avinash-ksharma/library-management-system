# Library Management System

A standalone desktop application for managing a small library. Built with **Python**, **Tkinter**, and **SQLite** as a BCA academic project.

The application supports two roles - Admin and Librarian - and handles book records, member records, book issue/return operations, stock updates, due dates, fines, and summary reports.

> **Project status:** Academic/demo project. It is not designed for production use or for storing real member information. Known security and functional limitations are documented below.

## Features

- Login screen with Admin and Librarian roles.
- Dashboard showing book titles, members, active issues, and total fines.
- Add and view books.
- Register and view library members.
- Issue a book for a 7-day loan period.
- Return books and calculate a late fine of Rs. 5 per day.
- Automatically update available book copies after issue and return.
- Prevent issue when a book is out of stock or the same member already holds the same book.
- Admin-only deletion of books and members, provided they have no issue history.
- Admin-only report screen showing issue and fine history.
- SQLite database with four related tables and integrity constraints.

## Screenshots

### Dashboard

![Library Management System dashboard](screenshots/dashboard.png)

### Manage books

![Manage books screen](screenshots/manage-books.png)

Additional screenshots can be added after replacing sample member details with clearly fictional data.

## Technology

| Component | Technology |
|---|---|
| Programming language | Python |
| Desktop interface | Tkinter |
| Database | SQLite |
| Database access | Python `sqlite3` module |
| Password hashing | Python `hashlib` module (SHA-256) |
| Date handling | Python `datetime` module |

The project uses Python's standard library. No third-party Python packages are required.

The project report records development and manual testing on Windows 11 with Python 3.14.3 and Tcl/Tk 8.6.15. The program has not been tested on every operating system or Python version.

## Repository structure

```text
library-management-system/
├── README.md
├── .gitignore
├── database.py
├── login.py
├── dashboard.py
├── books.py
├── members.py
├── issue_return.py
├── reports.py
├── schema.sql
├── screenshots/
│   ├── dashboard.png
│   ├── manage-books.png
│   └── README.md
└── docs/
    ├── ARCHITECTURE.md
    ├── DATABASE.md
    ├── KNOWN_LIMITATIONS.md
    └── MANUAL_TESTING.md
```

## Run on Windows

### 1. Install Python

Install Python 3 for Windows and ensure that Tcl/Tk (Tkinter) is included.

To verify Tkinter, open Command Prompt or PowerShell and run:

```powershell
py -m tkinter
```

A small test window should appear.

### 2. Download the repository

On GitHub, select **Code → Download ZIP**, extract the ZIP, and open the extracted folder.

Alternatively, clone it:

```powershell
git clone https://github.com/YOUR-USERNAME/library-management-system.git
cd library-management-system
```

Replace `YOUR-USERNAME` with your GitHub username.

### 3. Start the application

From the project folder, run:

```powershell
py login.py
```

On the first launch, the application creates `library.db` in the project folder and inserts the demonstration accounts and sample records.

No `pip install` command is needed.

## Demonstration login

The current source creates these fixed demonstration accounts:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Librarian | `librarian` | `lib123` |

These are public demo credentials, not secure deployment credentials. Do not reuse them for any real system.

## Database

The database is stored locally in `library.db`. It is generated automatically and is intentionally excluded from Git by `.gitignore`.

The four application tables are:

- `Users` - login username, password hash, and role.
- `Books` - title, author, category, total copies, and available copies.
- `Members` - member name, phone, email, and joining date.
- `Issues` - book/member references, issue date, due date, return date, and fine.

See [`docs/DATABASE.md`](docs/DATABASE.md) and [`schema.sql`](schema.sql).

## Application workflow

1. A user signs in as Admin or Librarian.
2. The dashboard displays the current summary figures.
3. The user can open the book, member, or issue/return screens.
4. When a book is issued, the application checks the member, book, available stock, and whether the member already has that book.
5. The due date is set to 7 days after the issue date and available stock is reduced by one.
6. When the book is returned, the application calculates any late fine and restores one available copy.
7. The Admin can view the issue/fine history and perform permitted deletions.

More detail is in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Important limitations

This version is intentionally small and has several limitations:

- It is designed for one computer and one user at a time.
- Book and member records cannot be edited or searched.
- User accounts cannot be created, removed, or changed through the application.
- Passwords use unsalted SHA-256. This is not an appropriate password-storage method for a production system.
- Demo usernames and passwords are fixed in the source.
- Loan period and fine rate are fixed in the program.
- There is no backup/restore, export, audit log, barcode support, or multi-computer access.
- The project was manually tested on one Windows machine; it does not include an automated test suite.

See [`docs/KNOWN_LIMITATIONS.md`](docs/KNOWN_LIMITATIONS.md) for the complete list and possible improvements.

## Academic context

Developed as a Bachelor of Computer Applications (BCA) academic project at Dr. B.C. Roy Academy of Professional Courses, Durgapur.

The repository contains the application source and supporting technical notes. The full academic report is not included because it contains student-identifying information and is not required to run the application. The public repository uses fictional placeholder member records in its first-run demo data rather than the personal-looking sample records shown in the report.

## Author

**Avinash Kumar**


## License

No license file is included yet. Add a license only after deciding whether and how you want others to reuse this code.
