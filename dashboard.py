import tkinter as tk
from tkinter import messagebox
import database
import login
import books
import members
import issue_return
import reports


def open_dashboard(role):
    dash_window = tk.Tk()
    dash_window.title("Library Management System - Dashboard")
    dash_window.geometry("950x560")
    dash_window.configure(bg="#f1f5f9")

    def open_manage_books():
        dash_window.destroy()
        books.open_books(role)

    def open_manage_members():
        dash_window.destroy()
        members.open_members(role)

    def open_issue_return_screen():
        dash_window.destroy()
        issue_return.open_issue_return(role)

    def open_reports_screen():
        if role != "Admin":
            messagebox.showerror("Access Denied", "Only Admin can view system reports.")
            return
        dash_window.destroy()
        reports.open_reports(role)

    def logout():
        dash_window.destroy()
        login.open_login()
    topbar = tk.Frame(dash_window, bg="#1e3a8a")
    topbar.pack(fill="x")
    lbl_title = tk.Label(topbar, text="LIBRARY MANAGEMENT SYSTEM", font=("Segoe UI", 14, "bold"), bg="#1e3a8a", fg="white", padx=20, pady=12)
    lbl_title.pack(side="left")
    lbl_role = tk.Label(topbar, text="Logged in as: " + role, font=("Segoe UI", 11, "bold"), bg="#1e3a8a", fg="yellow", padx=20)
    lbl_role.pack(side="right")
    sidebar = tk.Frame(dash_window, bg="#1e293b", padx=15, pady=20)
    sidebar.pack(side="left", fill="y")
    lbl_menu = tk.Label(sidebar, text="MAIN MENU", font=("Segoe UI", 11, "bold"), bg="#1e293b", fg="#94a3b8", pady=10)
    lbl_menu.pack()
    btn_books = tk.Button(sidebar, text="Manage Books", font=("Segoe UI", 11, "bold"), bg="#3b82f6", fg="white", width=20, pady=8, command=open_manage_books)
    btn_books.pack(pady=8)
    btn_members = tk.Button(sidebar, text="Manage Members", font=("Segoe UI", 11, "bold"), bg="#3b82f6", fg="white", width=20, pady=8, command=open_manage_members)
    btn_members.pack(pady=8)
    btn_issue = tk.Button(sidebar, text="Issue / Return Books", font=("Segoe UI", 11, "bold"), bg="#3b82f6", fg="white", width=20, pady=8, command=open_issue_return_screen)
    btn_issue.pack(pady=8)
    btn_reports = tk.Button(sidebar, text="View Reports", font=("Segoe UI", 11, "bold"), bg="#3b82f6", fg="white", width=20, pady=8, command=open_reports_screen)
    btn_reports.pack(pady=8)
    btn_logout = tk.Button(sidebar, text="Logout", font=("Segoe UI", 11, "bold"), bg="#dc2626", fg="white", width=20, pady=8, command=logout)
    btn_logout.pack(pady=25)
    content = tk.Frame(dash_window, bg="#f1f5f9", padx=25, pady=25)
    content.pack(side="left", fill="both", expand=True)
    lbl_overview = tk.Label(content, text="Dashboard Overview", font=("Segoe UI", 16, "bold"), bg="#f1f5f9", fg="#1e293b")
    lbl_overview.pack(anchor="w", pady=10)
    stats = database.get_dashboard_stats()
    total_books = stats[0]
    total_members = stats[1]
    active_issues = stats[2]
    total_fines = stats[3]
    stats_frame = tk.Frame(content, bg="#f1f5f9")
    stats_frame.pack(pady=10, anchor="w")
    box1 = tk.Frame(stats_frame, bg="#2563eb", padx=25, pady=20)
    box1.grid(row=0, column=0, padx=10, pady=10)
    tk.Label(box1, text="Total Book Titles", font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white", width=24, anchor="w").pack(anchor="w")
    tk.Label(box1, text=str(total_books), font=("Segoe UI", 22, "bold"), bg="#2563eb", fg="white").pack(anchor="w", pady=5)
    box2 = tk.Frame(stats_frame, bg="#16a34a", padx=25, pady=20)
    box2.grid(row=0, column=1, padx=10, pady=10)
    tk.Label(box2, text="Registered Members", font=("Segoe UI", 12, "bold"), bg="#16a34a", fg="white", width=24, anchor="w").pack(anchor="w")
    tk.Label(box2, text=str(total_members), font=("Segoe UI", 22, "bold"), bg="#16a34a", fg="white").pack(anchor="w", pady=5)
    box3 = tk.Frame(stats_frame, bg="#d97706", padx=25, pady=20)
    box3.grid(row=1, column=0, padx=10, pady=10)
    tk.Label(box3, text="Books Currently Issued", font=("Segoe UI", 12, "bold"), bg="#d97706", fg="white", width=24, anchor="w").pack(anchor="w")
    tk.Label(box3, text=str(active_issues), font=("Segoe UI", 22, "bold"), bg="#d97706", fg="white").pack(anchor="w", pady=5)
    box4 = tk.Frame(stats_frame, bg="#dc2626", padx=25, pady=20)
    box4.grid(row=1, column=1, padx=10, pady=10)
    tk.Label(box4, text="Total Fines Collected", font=("Segoe UI", 12, "bold"), bg="#dc2626", fg="white", width=24, anchor="w").pack(anchor="w")
    tk.Label(box4, text="Rs. " + str(total_fines), font=("Segoe UI", 22, "bold"), bg="#dc2626", fg="white").pack(anchor="w", pady=5)
    dash_window.mainloop()


if __name__ == "__main__":
    open_dashboard("Admin")
