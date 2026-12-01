import tkinter as tk
from tkinter import ttk
import database
import dashboard


def open_reports(role):
    reports_window = tk.Tk()
    reports_window.title("Library Management System - System Reports")
    reports_window.geometry("950x560")
    reports_window.configure(bg="#f1f5f9")

    def load_history():
        for item in tree.get_children():
            tree.delete(item)
        rows = database.get_all_issues_history()
        for row in rows:
            tree.insert("", tk.END, values=row)
        stats = database.get_dashboard_stats()
        lbl_books.config(text="Total Book Titles: " + str(stats[0]))
        lbl_members.config(text="Total Members: " + str(stats[1]))
        lbl_active.config(text="Books Currently Issued: " + str(stats[2]))
        lbl_fines.config(text="Total Fines Collected: Rs. " + str(stats[3]))

    def back_to_dashboard():
        reports_window.destroy()
        dashboard.open_dashboard(role)
    topbar = tk.Frame(reports_window, bg="#1e3a8a")
    topbar.pack(fill="x")
    lbl_title = tk.Label(topbar, text="SYSTEM REPORTS & HISTORY", font=("Segoe UI", 14, "bold"), bg="#1e3a8a", fg="white", padx=20, pady=12)
    lbl_title.pack(side="left")
    btn_back = tk.Button(topbar, text="Back to Dashboard", font=("Segoe UI", 10, "bold"), bg="#dc2626", fg="white", padx=12, pady=4, command=back_to_dashboard)
    btn_back.pack(side="right", padx=20)
    main_frame = tk.Frame(reports_window, bg="#f1f5f9", padx=20, pady=20)
    main_frame.pack(fill="both", expand=True)
    summary_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=20, pady=20)
    summary_box.pack(side="left", fill="y", padx=(0, 15))
    tk.Label(summary_box, text="Database Summary", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 15))
    lbl_books = tk.Label(summary_box, text="Total Book Titles: 0", font=("Segoe UI", 11), bg="white", pady=5)
    lbl_books.pack(anchor="w")
    lbl_members = tk.Label(summary_box, text="Total Members: 0", font=("Segoe UI", 11), bg="white", pady=5)
    lbl_members.pack(anchor="w")
    lbl_active = tk.Label(summary_box, text="Books Currently Issued: 0", font=("Segoe UI", 11), bg="white", pady=5)
    lbl_active.pack(anchor="w")
    lbl_fines = tk.Label(summary_box, text="Total Fines Collected: Rs. 0", font=("Segoe UI", 11, "bold"), fg="#dc2626", bg="white", pady=15)
    lbl_fines.pack(anchor="w")
    btn_refresh = tk.Button(summary_box, text="Refresh Data", font=("Segoe UI", 11, "bold"), bg="#2563eb", fg="white", width=22, pady=5, command=load_history)
    btn_refresh.pack(side="bottom", pady=10)
    table_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=15, pady=15)
    table_box.pack(side="left", fill="both", expand=True)
    tk.Label(table_box, text="Complete Issue & Fine History", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 10))
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1e3a8a", foreground="white")
    columns = ("Issue ID", "Book Title", "Member Name", "Issue Date", "Return Date", "Fine")
    tree = ttk.Treeview(table_box, columns=columns, show="headings", height=16)
    scrollbar = ttk.Scrollbar(table_box, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.heading("Issue ID", text="ID")
    tree.heading("Book Title", text="Book Title")
    tree.heading("Member Name", text="Member Name")
    tree.heading("Issue Date", text="Issue Date")
    tree.heading("Return Date", text="Return Date")
    tree.heading("Fine", text="Fine (Rs.)")
    tree.column("Issue ID", width=40, anchor="center")
    tree.column("Book Title", width=150)
    tree.column("Member Name", width=120)
    tree.column("Issue Date", width=90, anchor="center")
    tree.column("Return Date", width=90, anchor="center")
    tree.column("Fine", width=70, anchor="center")
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    load_history()
    reports_window.mainloop()


if __name__ == "__main__":
    open_reports("Admin")
