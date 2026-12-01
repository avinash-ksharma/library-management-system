import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import database
import dashboard


def open_members(role):
    members_window = tk.Tk()
    members_window.title("Library Management System - Manage Members")
    members_window.geometry("950x560")
    members_window.configure(bg="#f1f5f9")

    def load_members():
        for item in tree.get_children():
            tree.delete(item)
        rows = database.get_all_members()
        for row in rows:
            tree.insert("", tk.END, values=row)

    def save_member():
        name = entry_name.get().strip()
        phone = entry_phone.get().strip()
        email = entry_email.get().strip()
        if name == "" or phone == "" or email == "":
            messagebox.showwarning("Warning", "Please fill in all fields.")
            return
        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror("Error", "Phone number must be 10 digits.")
            return
        if "@" not in email or "." not in email:
            messagebox.showerror("Error", "Please enter a valid email address.")
            return
        added = database.add_member(name, phone, email)
        if added:
            messagebox.showinfo("Success", "Member registered successfully!")
            entry_name.delete(0, tk.END)
            entry_phone.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            load_members()
        else:
            messagebox.showerror("Error", "This email address is already registered.")

    def remove_member():
        if role != "Admin":
            messagebox.showerror("Access Denied", "Only Admin can delete members.")
            return
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a member from the table to delete.")
            return
        item_values = tree.item(selected[0])["values"]
        member_id = item_values[0]
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this member?")
        if confirm:
            success = database.delete_member(member_id)
            if success:
                messagebox.showinfo("Deleted", "Member deleted successfully.")
                load_members()
            else:
                messagebox.showerror("Error", "Cannot delete this member because they have issue records.")

    def back_to_dashboard():
        members_window.destroy()
        dashboard.open_dashboard(role)
    topbar = tk.Frame(members_window, bg="#1e3a8a")
    topbar.pack(fill="x")
    lbl_title = tk.Label(topbar, text="MANAGE LIBRARY MEMBERS", font=("Segoe UI", 14, "bold"), bg="#1e3a8a", fg="white", padx=20, pady=12)
    lbl_title.pack(side="left")
    btn_back = tk.Button(topbar, text="Back to Dashboard", font=("Segoe UI", 10, "bold"), bg="#dc2626", fg="white", padx=12, pady=4, command=back_to_dashboard)
    btn_back.pack(side="right", padx=20)
    main_frame = tk.Frame(members_window, bg="#f1f5f9", padx=20, pady=20)
    main_frame.pack(fill="both", expand=True)
    form_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=20, pady=20)
    form_box.pack(side="left", fill="y", padx=(0, 15))
    tk.Label(form_box, text="Register Member", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 15))
    tk.Label(form_box, text="Full Name", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_name = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_name.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Phone (10 Digits)", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_phone = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_phone.pack(pady=(4, 12), ipady=3)
    tk.Label(form_box, text="Email Address", font=("Segoe UI", 10, "bold"), bg="white").pack(anchor="w")
    entry_email = tk.Entry(form_box, font=("Segoe UI", 11), width=25, bg="#f1f5f9", bd=1, relief="solid")
    entry_email.pack(pady=(4, 18), ipady=3)
    btn_add = tk.Button(form_box, text="Register Member", font=("Segoe UI", 11, "bold"), bg="#16a34a", fg="white", width=22, pady=5, command=save_member)
    btn_add.pack(pady=5)
    btn_del = tk.Button(form_box, text="Delete Selected Member", font=("Segoe UI", 11, "bold"), bg="#ef4444", fg="white", width=22, pady=5, command=remove_member)
    btn_del.pack(pady=8)
    table_box = tk.Frame(main_frame, bg="white", bd=2, relief="groove", padx=15, pady=15)
    table_box.pack(side="left", fill="both", expand=True)
    tk.Label(table_box, text="Registered Library Members", font=("Segoe UI", 14, "bold"), bg="white", fg="#1e293b").pack(anchor="w", pady=(0, 10))
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
    style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#1e3a8a", foreground="white")
    columns = ("ID", "Name", "Phone", "Email", "Join Date")
    tree = ttk.Treeview(table_box, columns=columns, show="headings", height=16)
    scrollbar = ttk.Scrollbar(table_box, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.heading("ID", text="ID")
    tree.heading("Name", text="Full Name")
    tree.heading("Phone", text="Phone")
    tree.heading("Email", text="Email")
    tree.heading("Join Date", text="Join Date")
    tree.column("ID", width=45, anchor="center")
    tree.column("Name", width=150)
    tree.column("Phone", width=110, anchor="center")
    tree.column("Email", width=170)
    tree.column("Join Date", width=100, anchor="center")
    tree.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")
    load_members()
    members_window.mainloop()


if __name__ == "__main__":
    open_members("Admin")
