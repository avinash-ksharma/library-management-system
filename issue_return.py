import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import database
import dashboard


def open_issue_return(role):
    issue_window = tk.Tk()
    issue_window.title("Library Management System - Issue and Return Books")
    issue_window.geometry("950x560")
    issue_window.configure(bg="#f1f5f9")

    def load_issued_books():
        for item in tree.get_children():
            tree.delete(item)
        rows = database.get_active_issues()
        for row in rows:
            tree.insert("", tk.END, values=row)

    def handle_issue():
        book_id_text = entry_book_id.get().strip()
        member_id_text = entry_member_id.get().strip()
        if book_id_text == "" or member_id_text == "":
            messagebox.showwarning("Warning", "Please enter both Book ID and Member ID.")
            return
        if not book_id_text.isdigit() or not member_id_text.isdigit():
            messagebox.showerror("Error", "Book ID and Member ID must be numbers.")
            return
        book_id = int(book_id_text)
        member_id = int(member_id_text)
        status = database.issue_book(book_id, member_id)
        if status == "NO_MEMBER":
            messagebox.showerror("Error", "Member ID does not exist.")
        elif status == "NO_BOOK":
            messagebox.showerror("Error", "Book ID does not exist in library.")
        elif status == "NO_STOCK":
            messagebox.showerror("Out of Stock", "Zero available copies left for this book.")
        elif status == "ALREADY_ISSUED":
            messagebox.showerror("Error", "This member already has this book issued.")
        elif status == "SUCCESS":
            messagebox.showinfo("Success", "Book issued successfully for 7 days!")
            entry_book_id.delete(0, tk.END)
            entry_member_id.delete(0, tk.END)
            load_issued_books()

    def handle_return():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select an issued book from the table to return.")
            return
        item_values = tree.item(selected[0])["values"]
        issue_id = item_values[0]
        confirm = messagebox.askyesno("Confirm Return", "Do you want to mark this book as returned?")
        if confirm:
            fine = database.return_book(issue_id)
            if fine is not None:
                if fine > 0:
                    messagebox.showinfo("Book Returned", "Book returned late. Fine collected: Rs. " + str(fine))
                else:
                    messagebox.showinfo("Book Returned", "Book returned on time. Fine: Rs. 0")
                load_issued_books()

    def back_to_dashboard():
        issue_window.destroy()
        dashboard.open_dashboard(role)
    topbar = tk.Frame(issue_window, bg="#1e3a8a")
    topbar.pack(fill="x")
    lbl_title = tk.Label(topbar, text="ISSUE AND RETURN BOOKS", font=("Segoe UI", 14, "bold"), bg="#1e3a8a", fg="white", padx=20, pady=12)
    lbl_title.pack(side="left")
    btn_back = tk.Button(topbar, text="Back to Dashboard", font=("Segoe UI", 10, "bold"), bg="#dc2626", fg="white", padx=12, pady=4, command=back_to_dashboard)
    btn_back.pack(side="right", padx=20)
    main_frame = tk.Frame(issue_window, bg="#f1f5f9", padx=20, pady=20)
    main_frame.pack(fill="both", expand=True)
    form_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=20, pady=20)
    form_box.pack(side="left", fill="y", padx=(0, 15))
    tk.Label(form_box, text="Issue a Book", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 15))
    tk.Label(form_box, text="Enter Book ID", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_book_id = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_book_id.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Enter Member ID", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_member_id = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_member_id.pack(pady=(4, 18), ipady=3)
    btn_issue = tk.Button(form_box, text="Issue Book (7 Days)", font=("Segoe UI", 11, "bold"), bg="#2563eb", fg="white", width=22, pady=5, command=handle_issue)
    btn_issue.pack(pady=5)
    tk.Label(form_box, text="Return a Book", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(25, 10))
    tk.Label(form_box, text="Select a row in the table\nand click Return below:", font=("Segoe UI", 9), bg="white", fg="#64748b", justify="left").pack(anchor="w", pady=(0, 10))
    btn_return = tk.Button(form_box, text="Return Selected Book", font=("Segoe UI", 11, "bold"), bg="#16a34a", fg="white", width=22, pady=5, command=handle_return)
    btn_return.pack(pady=5)
    table_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=15, pady=15)
    table_box.pack(side="left", fill="both", expand=True)
    tk.Label(table_box, text="Currently Issued Books", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 10))
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1e3a8a", foreground="white")
    columns = ("Issue ID", "Book ID", "Book Title", "Member Name", "Issue Date", "Due Date")
    tree = ttk.Treeview(table_box, columns=columns, show="headings", height=16)
    scrollbar = ttk.Scrollbar(table_box, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.heading("Issue ID", text="Issue ID")
    tree.heading("Book ID", text="Book ID")
    tree.heading("Book Title", text="Book Title")
    tree.heading("Member Name", text="Member Name")
    tree.heading("Issue Date", text="Issue Date")
    tree.heading("Due Date", text="Due Date")
    tree.column("Issue ID", width=60, anchor="center")
    tree.column("Book ID", width=60, anchor="center")
    tree.column("Book Title", width=150)
    tree.column("Member Name", width=120)
    tree.column("Issue Date", width=95, anchor="center")
    tree.column("Due Date", width=95, anchor="center")
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    load_issued_books()
    issue_window.mainloop()


if __name__ == "__main__":
    open_issue_return("Admin")
