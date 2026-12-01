# Library Management System

A desktop-based Library Management System developed using **Python**, **Tkinter**, and **SQLite** as a BCA academic project.

The application helps manage library books, members, book issuing and returns, available stock, due dates, late fines, and issue history. It provides separate Admin and Librarian roles.

> **Project status:** Academic/demo project. This application is intended for demonstration and learning purposes. It is not designed for production use or for storing real member information.

## Features

- Login system with Admin and Librarian roles.
- Dashboard displaying total book titles, registered members, currently issued books, and total fines.
- Add and view books.
- Register and view library members.
- Issue books with a 7-day loan period.
- Return books and calculate late fines at Rs. 5 per late calendar day.
- Automatically update available book copies after issuing and returning books.
- Prevent issuing books when no copies are available.
- Prevent the same member from holding the same book more than once at a time.
- Admin-only deletion of books and members, provided they have no issue history.
- Admin-only reports showing issue and fine history.
- SQLite database with four related tables and integrity constraints.

## Screenshots

### Dashboard

![Library Management System Dashboard](screenshots/dashboard.png)

### Manage Books

![Manage Books Screen](screenshots/manage-books.png)

The screenshots show the application's demonstration data. Any additional screenshots should use fictional member details and must not contain real personal information.

## Technologies Used

| Component | Technology |
|---|---|
| Programming language | Python |
| Desktop interface | Tkinter |
| Database | SQLite |
| Database connectivity | Python `sqlite3` |
| Password hashing | Python `hashlib` (SHA-256) |
| Date handling | Python `datetime` |

The application uses Python's standard library. No third-party Python packages are required.

The project report records development and manual testing on Windows 11 using Python 3.14.3, Tcl/Tk 8.6.15, and SQLite 3.47.2. Compatibility with other operating systems and Python versions has not been established.

## Repository Structure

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

## How to Run on Windows

### 1. Install Python

Install Python 3 for Windows and make sure the Tcl/Tk component is included so that Tkinter is available.

To verify Tkinter, open Command Prompt or PowerShell and run:

```powershell
py -m tkinter
```

A small test window should appear. Close it after verification.

### 2. Download the Project

You can download the project directly:

1. Open this repository on GitHub.
2. Click **Code**.
3. Select **Download ZIP**.
4. Extract the downloaded ZIP file.
5. Open the extracted `library-management-system` folder.

Alternatively, clone the repository using Git:

```powershell
git clone https://github.com/avinash-ksharma/library-management-system.git
cd library-management-system
```

### 3. Start the Application

Open Command Prompt or PowerShell in the project folder and run:

```powershell
py login.py
```

On the first launch, the application creates the local `library.db` database and inserts the demonstration accounts and sample records.

No `pip install` command is required.

## Demonstration Login

The application creates the following fixed demonstration accounts:

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Librarian | `librarian` | `lib123` |

These are publicly documented demonstration credentials. They are not suitable for a real deployment and must not be reused for real accounts.

## Database

The application uses a local SQLite database named `library.db`. It is created automatically when the application is started for the first time.

The database contains four main tables:

| Table | Purpose |
|---|---|
| `Users` | Stores login usernames, password hashes, and user roles. |
| `Books` | Stores book titles, authors, categories, total copies, and available copies. |
| `Members` | Stores member names, phone numbers, email addresses, and joining dates. |
| `Issues` | Stores book/member references, issue dates, due dates, return dates, and fines. |

The database file is excluded from Git through `.gitignore`.

For more information, see:

- [Database Documentation](docs/DATABASE.md)
- [Database Schema](schema.sql)

## Application Workflow

1. The user signs in using an Admin or Librarian account.
2. The dashboard displays the current library summary.
3. The user can access the book, member, and issue/return sections.
4. When a book is issued, the application checks the member, book, available stock, and existing active issues.
5. The due date is set to seven days after the issue date, and the available copy count decreases by one.
6. When a book is returned, the application calculates any late fine and increases the available copy count.
7. The Admin can access issue/fine reports and perform permitted book and member deletions.

For the technical design, see [Architecture Documentation](docs/ARCHITECTURE.md).

## Known Limitations

This is a small academic project and has the following limitations:

- The application is designed for one computer and one user at a time.
- Book and member records cannot currently be edited, searched, or filtered.
- User accounts cannot be created, removed, or modified through the application.
- Passwords use unsalted SHA-256 hashing, which is not suitable for production password storage.
- Demonstration usernames and passwords are fixed in the source code.
- The loan period and fine rate are fixed in the program.
- There is no borrowing quota limiting the number of different books held by a member.
- The system tracks the number of copies of a title, not individual physical copies or barcodes.
- Issue records do not identify which staff account performed the transaction.
- Input validation is basic, and some unusually large numeric inputs may cause errors.
- There is no database backup/restore, report export, or activity logging.
- The project has manual testing documentation but does not include an automated test suite.

See [Known Limitations and Future Improvements](docs/KNOWN_LIMITATIONS.md) for further details.

## Testing

The project report documents manual functional, validation, integration, access-control, and path testing on one Windows 11 computer.

The manual testing notes describe checks for login, role permissions, book/member validation, issue/return operations, stock updates, fine calculations, and reports.

See [Manual Testing Documentation](docs/MANUAL_TESTING.md).

These are documented manual tests. They do not establish production-level reliability.

## Academic Context

Developed as a Bachelor of Computer Applications (BCA) academic project at **Dr. B.C. Roy Academy of Professional Courses, Durgapur**.

The repository contains the application source code and supporting technical documentation. The full academic report is not included because it contains student-identifying information and is not required to run the application.

## Author

**Avinash Kumar**

## License

No license file is currently included. Contact the author before reusing or distributing this project.
## License

No license file is included yet. Add a license only after deciding whether and how you want others to reuse this code.
