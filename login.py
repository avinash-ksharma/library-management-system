import tkinter as tk
from tkinter import messagebox
import database
import dashboard


def open_login():
    root = tk.Tk()
    root.title("Library Management System - Login")
    root.geometry("850x520")
    root.configure(bg="#dce4ec")

    def attempt_login():
        username = entry_user.get().strip()
        password = entry_pass.get()
        if username == "" or password == "":
            messagebox.showwarning("Warning", "Please enter both username and password.")
            return
        role = database.verify_login(username, password)
        if role is not None:
            root.destroy()
            dashboard.open_dashboard(role)
        else:
            messagebox.showerror("Error", "Invalid username or password.")
            entry_pass.delete(0, tk.END)

    def jump_to_password(event):
        entry_pass.focus()

    def press_enter_login(event):
        attempt_login()
    # Top Banner
    header = tk.Frame(root, bg="#1e3a8a")
    header.pack(fill="x")
    title_label = tk.Label(header, text="LIBRARY MANAGEMENT SYSTEM", font=("Segoe UI", 15, "bold"), bg="#1e3a8a", fg="white", pady=14)
    title_label.pack()
    # Center Login Box
    login_box = tk.Frame(root, bg="white", bd=2, relief="groove", padx=35, pady=30)
    login_box.pack(pady=60)
    heading = tk.Label(login_box, text="Sign In", font=("Segoe UI", 16, "bold"), bg="white", fg="#1e293b")
    heading.pack(pady=5)
    # Username
    lbl_user = tk.Label(login_box, text="Username", font=("Segoe UI", 11, "bold"), bg="white")
    lbl_user.pack(anchor="w", pady=4)
    entry_user = tk.Entry(login_box, font=("Segoe UI", 12), width=26, bg="#f1f5f9", bd=1, relief="solid")
    entry_user.pack(pady=5, ipady=4)
    # Password
    lbl_pass = tk.Label(login_box, text="Password", font=("Segoe UI", 11, "bold"), bg="white")
    lbl_pass.pack(anchor="w", pady=4)
    entry_pass = tk.Entry(login_box, font=("Segoe UI", 12), width=26, bg="#f1f5f9", show="*", bd=1, relief="solid")
    entry_pass.pack(pady=5, ipady=4)
    # Login Button
    btn_login = tk.Button(login_box, text="Login", font=("Segoe UI", 11, "bold"), bg="#2563eb", fg="white", width=24, pady=5, command=attempt_login)
    btn_login.pack(pady=20)
    # Enter key shortcuts
    entry_user.focus()
    entry_user.bind("<Return>", jump_to_password)
    entry_pass.bind("<Return>", press_enter_login)
    root.mainloop()


if __name__ == "__main__":
    database.init_db()
    open_login()
