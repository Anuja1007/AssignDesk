import tkinter as tk
from tkinter import messagebox
from db import get_connection
from teacher_dashboard import teacher_dashboard  # ✅ Make sure this file exists and is named properly

def teacher_login():
    def login():
        email = email_entry.get()
        password = password_entry.get()

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)  # ✅ So we can access user['user_id']
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s AND role = 'teacher'", (email, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            messagebox.showinfo("Success", "Login successful!")
            login_window.destroy()  # ✅ Close the login window
            teacher_dashboard(user['user_id'])  # ✅ Pass teacher_id to dashboard
        else:
            messagebox.showerror("Error", "Invalid email or password.")

    def forgot_password():
        def verify_email():
            user_email = email_entry_forgot.get()

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT security_question FROM users WHERE email = %s AND role = 'teacher'", (user_email,))
            result = cursor.fetchone()
            conn.close()

            if result:
                question_label.config(text=f"Security Question: {result[0]}")
                verify_btn.config(state="disabled")
                email_entry_forgot.config(state="disabled")
                answer_frame.pack(pady=10)
            else:
                messagebox.showerror("Error", "Email not found.")

        def reset_password():
            user_email = email_entry_forgot.get()
            answer = answer_entry.get()
            new_pwd = new_password_entry.get()

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT security_answer FROM users WHERE email = %s AND role = 'teacher'", (user_email,))
            result = cursor.fetchone()

            if result and result[0] == answer:
                cursor.execute("UPDATE users SET password = %s WHERE email = %s", (new_pwd, user_email))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Password reset successfully!")
                forgot_window.destroy()
            else:
                conn.close()
                messagebox.showerror("Error", "Incorrect security answer.")

        forgot_window = tk.Toplevel()
        forgot_window.title("Forgot Password")
        forgot_window.geometry("400x350")
        forgot_window.config(bg="white")

        tk.Label(forgot_window, text="🔐 Forgot Password", font=("Arial", 14, "bold"), bg="white").pack(pady=10)

        tk.Label(forgot_window, text="Enter your registered email:", bg="white").pack()
        email_entry_forgot = tk.Entry(forgot_window, width=30)
        email_entry_forgot.pack(pady=5)

        verify_btn = tk.Button(forgot_window, text="Verify Email", command=verify_email, bg="#ccf2f4")
        verify_btn.pack(pady=5)

        question_label = tk.Label(forgot_window, text="", bg="white", font=("Arial", 10, "italic"))
        question_label.pack(pady=5)

        answer_frame = tk.Frame(forgot_window, bg="white")
        tk.Label(answer_frame, text="Answer:", bg="white").pack()
        answer_entry = tk.Entry(answer_frame)
        answer_entry.pack(pady=3)

        tk.Label(answer_frame, text="New Password:", bg="white").pack()
        new_password_entry = tk.Entry(answer_frame, show="*")
        new_password_entry.pack(pady=3)

        tk.Button(answer_frame, text="Reset Password", command=reset_password, bg="#b6e2d3").pack(pady=10)

    # Main login window
    login_window = tk.Toplevel()
    login_window.title("Teacher Login")
    login_window.geometry("400x300")
    login_window.config(bg="white")

    tk.Label(login_window, text="🧑‍🏫 Teacher Login", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    tk.Label(login_window, text="Email", bg="white").pack()
    email_entry = tk.Entry(login_window)
    email_entry.pack(pady=5)

    tk.Label(login_window, text="Password", bg="white").pack()
    password_entry = tk.Entry(login_window, show="*")
    password_entry.pack(pady=5)

    tk.Button(login_window, text="Login", command=login, bg="#ccf2f4").pack(pady=10)
    tk.Button(login_window, text="Forgot Password?", command=forgot_password, fg="blue", bg="white", relief="flat").pack()
