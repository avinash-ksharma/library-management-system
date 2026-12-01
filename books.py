import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import database
import dashboard


def open_books(role):
    books_window = tk.Tk()
    books_window.title("Library Management System - Manage Books")
    books_window.geometry("950x560")
    books_window.configure(bg="#f1f5f9")

    def load_books():
        for item in tree.get_children():
            tree.delete(item)
        rows = database.get_all_books()
        for row in rows:
            tree.insert("", tk.END, values=row)

    def save_book():
        title = entry_title.get().strip()
        author = entry_author.get().strip()
        category = entry_category.get().strip()
        copies_text = entry_copies.get().strip()
        if title == "" or author == "" or category == "" or copies_text == "":
            messagebox.showwarning("Warning", "Please fill in all fields.")
            return
        if not copies_text.isdigit() or int(copies_text) <= 0:
            messagebox.showerror("Error", "Total copies must be a positive number.")
            return
        total_copies = int(copies_text)
        database.add_book(title, author, category, total_copies)
        messagebox.showinfo("Success", "Book added successfully!")
        entry_title.delete(0, tk.END)
        entry_author.delete(0, tk.END)
        entry_category.delete(0, tk.END)
        entry_copies.delete(0, tk.END)
        load_books()

    def remove_book():
        if role != "Admin":
            messagebox.showerror("Access Denied", "Only Admin can delete books.")
            return
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a book from the table to delete.")
            return
        item_values = tree.item(selected[0])["values"]
        book_id = item_values[0]
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this book?")
        if confirm:
            success = database.delete_book(book_id)
            if success:
                messagebox.showinfo("Deleted", "Book deleted successfully.")
                load_books()
            else:
                messagebox.showerror("Error", "Cannot delete this book because it has issue records.")

    def back_to_dashboard():
        books_window.destroy()
        dashboard.open_dashboard(role)
    topbar = tk.Frame(books_window, bg="#1e3a8a")
    topbar.pack(fill="x")
    lbl_title = tk.Label(topbar, text="MANAGE BOOKS INVENTORY", font=("Segoe UI", 14, "bold"), bg="#1e3a8a", fg="white", padx=20, pady=12)
    lbl_title.pack(side="left")
    btn_back = tk.Button(topbar, text="Back to Dashboard", font=("Segoe UI", 10, "bold"), bg="#dc2626", fg="white", padx=12, pady=4, command=back_to_dashboard)
    btn_back.pack(side="right", padx=20)
    main_frame = tk.Frame(books_window, bg="#f1f5f9", padx=20, pady=20)
    main_frame.pack(fill="both", expand=True)
    form_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=20, pady=20)
    form_box.pack(side="left", fill="y", padx=(0, 15))
    tk.Label(form_box, text="Add New Book", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 15))
    tk.Label(form_box, text="Book Title", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_title = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_title.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Author Name", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_author = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_author.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Category (e.g. CS, Math)", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_category = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_category.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Total Copies", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_copies = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_copies.pack(pady=(4, 18), ipady=3)
    btn_add = tk.Button(form_box, text="Add Book", font=("Segoe UI", 11, "bold"), bg="#2563eb", fg="white", width=22, pady=5, command=save_book)
    btn_add.pack(pady=5)
    btn_del = tk.Button(form_box, text="Delete Selected Book", font=("Segoe UI", 11, "bold"), bg="#ef4444", fg="white", width=22, pady=5, command=remove_book)
    btn_del.pack(pady=8)
    table_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=15, pady=15)
    table_box.pack(side="left", fill="both", expand=True)
    tk.Label(table_box, text="Current Books in Library", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 10))
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1e3a8a", foreground="white")
    columns = ("ID", "Title", "Author", "Category", "Total", "Available")
    tree = ttk.Treeview(table_box, columns=columns, show="headings", height=16)
    scrollbar = ttk.Scrollbar(table_box, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.heading("ID", text="ID")
    tree.heading("Title", text="Book Title")
    tree.heading("Author", text="Author")
    tree.heading("Category", text="Category")
    tree.heading("Total", text="Total")
    tree.heading("Available", text="Available")
    tree.column("ID", width=40, anchor="center")
    tree.column("Title", width=170)
    tree.column("Author", width=130)
    tree.column("Category", width=90)
    tree.column("Total", width=55, anchor="center")
    tree.column("Available", width=65, anchor="center")
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    load_books()
    books_window.mainloop()


if __name__ == "__main__":
    open_books("Admin")
