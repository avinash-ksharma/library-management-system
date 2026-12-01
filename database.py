import sqlite3
import hashlib
import datetime
import os
DB_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.db")


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def hash_password(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def verify_login(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT role FROM Users WHERE username = ? AND password = ?",
        (username, hash_password(password))
    )
    result = cursor.fetchone()
    conn.close()
    if result:
        return result[0]
    return None


def get_dashboard_stats():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Books")
    total_books = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM Members")
    total_members = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM Issues WHERE return_date IS NULL")
    active_issues = cursor.fetchone()[0]
    cursor.execute("SELECT IFNULL(SUM(fine), 0) FROM Issues")
    total_fines = cursor.fetchone()[0]
    conn.close()
    return [total_books, total_members, active_issues, total_fines]


def add_book(title, author, category, total_copies):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES (?, ?, ?, ?, ?)",
        (title, author, category, total_copies, total_copies)
    )
    conn.commit()
    conn.close()


def get_all_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT book_id, title, author, category, total_copies, available_copies FROM Books")
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Issues WHERE book_id = ?", (book_id,))
    count = cursor.fetchone()[0]
    if count > 0:
        conn.close()
        return False
    cursor.execute("DELETE FROM Books WHERE book_id = ?", (book_id,))
    conn.commit()
    conn.close()
    return True


def add_member(name, phone, email):
    conn = get_connection()
    cursor = conn.cursor()
    join_date = str(datetime.date.today())
    try:
        cursor.execute(
            "INSERT INTO Members (name, phone, email, join_date) VALUES (?, ?, ?, ?)",
            (name, phone, email, join_date)
        )
        conn.commit()
        conn.close()
        return True
    except sqlite3.IntegrityError:
        conn.close()
        return False


def get_all_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT member_id, name, phone, email, join_date FROM Members")
    rows = cursor.fetchall()
    conn.close()
    return rows


def delete_member(member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Issues WHERE member_id = ?", (member_id,))
    count = cursor.fetchone()[0]
    if count > 0:
        conn.close()
        return False
    cursor.execute("DELETE FROM Members WHERE member_id = ?", (member_id,))
    conn.commit()
    conn.close()
    return True


def issue_book(book_id, member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT member_id FROM Members WHERE member_id = ?", (member_id,))
    member_row = cursor.fetchone()
    if member_row is None:
        conn.close()
        return "NO_MEMBER"
    cursor.execute("SELECT available_copies FROM Books WHERE book_id = ?", (book_id,))
    book_row = cursor.fetchone()
    if book_row is None:
        conn.close()
        return "NO_BOOK"
    if book_row[0] <= 0:
        conn.close()
        return "NO_STOCK"
    cursor.execute(
        "SELECT COUNT(*) FROM Issues WHERE book_id = ? AND member_id = ? AND return_date IS NULL",
        (book_id, member_id)
    )
    if cursor.fetchone()[0] > 0:
        conn.close()
        return "ALREADY_ISSUED"
    today = datetime.date.today()
    due = today + datetime.timedelta(days=7)
    issue_date_str = str(today)
    due_date_str = str(due)
    cursor.execute(
        "INSERT INTO Issues (book_id, member_id, issue_date, due_date) VALUES (?, ?, ?, ?)",
        (book_id, member_id, issue_date_str, due_date_str)
    )
    cursor.execute(
        "UPDATE Books SET available_copies = available_copies - 1 WHERE book_id = ?",
        (book_id,)
    )
    conn.commit()
    conn.close()
    return "SUCCESS"


def get_active_issues():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT Issues.issue_id, Issues.book_id, Books.title, Members.name, Issues.issue_date, Issues.due_date
        FROM Issues
        JOIN Books ON Issues.book_id = Books.book_id
        JOIN Members ON Issues.member_id = Members.member_id
        WHERE Issues.return_date IS NULL
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def return_book(issue_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT book_id, due_date FROM Issues WHERE issue_id = ? AND return_date IS NULL", (issue_id,))
    row = cursor.fetchone()
    if row is None:
        conn.close()
        return None
    book_id = row[0]
    due_date_str = row[1]
    today = datetime.date.today()
    due_date = datetime.date.fromisoformat(due_date_str)
    fine = 0.0
    if today > due_date:
        days_late = (today - due_date).days
        fine = days_late * 5.0
    return_date_str = str(today)
    cursor.execute(
        "UPDATE Issues SET return_date = ?, fine = ? WHERE issue_id = ?",
        (return_date_str, fine, issue_id)
    )
    cursor.execute(
        "UPDATE Books SET available_copies = available_copies + 1 WHERE book_id = ?",
        (book_id,)
    )
    conn.commit()
    conn.close()
    return fine


def get_all_issues_history():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT Issues.issue_id, Books.title, Members.name, Issues.issue_date,
               IFNULL(Issues.return_date, 'Not Returned'), Issues.fine
        FROM Issues
        JOIN Books ON Issues.book_id = Books.book_id
        JOIN Members ON Issues.member_id = Members.member_id
        ORDER BY Issues.issue_id DESC
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('Admin', 'Librarian'))
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            total_copies INTEGER NOT NULL CHECK(total_copies >= 0),
            available_copies INTEGER NOT NULL CHECK(available_copies >= 0 AND available_copies <= total_copies)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Members (
            member_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT UNIQUE,
            join_date TEXT NOT NULL
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Issues (
            issue_id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER NOT NULL,
            member_id INTEGER NOT NULL,
            issue_date TEXT NOT NULL,
            due_date TEXT NOT NULL,
            return_date TEXT,
            fine REAL DEFAULT 0.0,
            FOREIGN KEY (book_id) REFERENCES Books(book_id),
            FOREIGN KEY (member_id) REFERENCES Members(member_id)
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM Users WHERE username = 'admin'")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO Users (username, password, role) VALUES (?, ?, ?)",
            ("admin", hash_password("admin123"), "Admin")
        )
    cursor.execute("SELECT COUNT(*) FROM Users WHERE username = 'librarian'")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO Users (username, password, role) VALUES (?, ?, ?)",
            ("librarian", hash_password("lib123"), "Librarian")
        )
    # Seed sample books, members, and issues if database is empty
    cursor.execute("SELECT COUNT(*) FROM Books")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES ('Let Us C', 'Yashavant Kanetkar', 'Programming', 5, 4)")
        cursor.execute("INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES ('Java: The Complete Reference', 'Herbert Schildt', 'Programming', 4, 3)")
        cursor.execute("INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES ('Database System Concepts', 'Abraham Silberschatz', 'DBMS', 3, 3)")
        cursor.execute("INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES ('Computer System Architecture', 'M. Morris Mano', 'Hardware', 4, 4)")
        cursor.execute("INSERT INTO Books (title, author, category, total_copies, available_copies) VALUES ('Operating System Concepts', 'Peter Baer Galvin', 'OS', 3, 3)")
        today = str(datetime.date.today())
        cursor.execute("INSERT INTO Members (name, phone, email, join_date) VALUES ('Demo Member One', '9000000001', 'member1@example.com', ?)", (today,))
        cursor.execute("INSERT INTO Members (name, phone, email, join_date) VALUES ('Demo Member Two', '9000000002', 'member2@example.com', ?)", (today,))
        cursor.execute("INSERT INTO Members (name, phone, email, join_date) VALUES ('Demo Member Three', '9000000003', 'member3@example.com', ?)", (today,))
        # 1. Past issue returned 4 days late (Fine Rs. 20)
        cursor.execute(
            "INSERT INTO Issues (book_id, member_id, issue_date, due_date, return_date, fine) VALUES (3, 1, '2026-10-15', '2026-10-22', '2026-10-26', 20.0)"
        )
        # 2. Active overdue issue (available_copies for book 1 is already set to 4 above)
        cursor.execute(
            "INSERT INTO Issues (book_id, member_id, issue_date, due_date, return_date, fine) VALUES (1, 2, '2026-10-20', '2026-10-27', NULL, 0.0)"
        )
        # 3. Active on-time issue (available_copies for book 2 is already set to 3 above)
        due_future = str(datetime.date.today() + datetime.timedelta(days=5))
        cursor.execute(
            "INSERT INTO Issues (book_id, member_id, issue_date, due_date, return_date, fine) VALUES (2, 3, ?, ?, NULL, 0.0)",
            (today, due_future)
        )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully! library.db is ready.")
