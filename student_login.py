import tkinter as tk
from tkinter import messagebox
from db import get_connection
from student_dashboard import student_dashboard  # ✅ make sure this is imported

def student_login():
    def login():
        email = entry_email.get()
        password = entry_password.get()

        if not email or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM users WHERE email=%s AND password=%s AND role='student'", (email, password))
            user = cursor.fetchone()
            conn.close()

            if user:
                messagebox.showinfo("Success", "Login successful!")
                login_win.destroy()  # ✅ Close login window
                student_dashboard(user['user_id'])  # ✅ Open student dashboard with student_id
            else:
                messagebox.showerror("Error", "Invalid credentials or not a student account.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    login_win = tk.Toplevel()
    login_win.title("Student Login")
    login_win.geometry("400x300")
    login_win.configure(bg="white")

    tk.Label(login_win, text="🎓 Student Login", font=("Arial", 16, "bold"), bg="white").pack(pady=20)

    tk.Label(login_win, text="Email", bg="white").pack()
    entry_email = tk.Entry(login_win, width=30)
    entry_email.pack(pady=5)

    tk.Label(login_win, text="Password", bg="white").pack()
    entry_password = tk.Entry(login_win, width=30, show="*")
    entry_password.pack(pady=5)

    tk.Button(login_win, text="Login", command=login, bg="#4CAF50", fg="white").pack(pady=20)
