import tkinter as tk
from tkinter import messagebox
import mysql.connector
from db import get_connection

def student_signup():
    def register_student():
        name = name_entry.get()
        email = email_entry.get()
        password = password_entry.get()
        question = question_entry.get()
        answer = answer_entry.get()

        if not all([name, email, password, question, answer]):
            messagebox.showerror("Error", "All fields are required!")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()

            # Insert student
            cursor.execute("""
                INSERT INTO users (name, email, password, role, security_question, security_answer)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (name, email, password, 'student', question, answer))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Student registered successfully!")
            signup_window.destroy()

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", str(err))

    signup_window = tk.Toplevel()
    signup_window.title("Student Signup")
    signup_window.geometry("400x400")
    signup_window.config(bg="white")

    tk.Label(signup_window, text="Student Signup", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    # Fields
    tk.Label(signup_window, text="Name", bg="white").pack()
    name_entry = tk.Entry(signup_window)
    name_entry.pack(pady=5)

    tk.Label(signup_window, text="Email", bg="white").pack()
    email_entry = tk.Entry(signup_window)
    email_entry.pack(pady=5)

    tk.Label(signup_window, text="Password", bg="white").pack()
    password_entry = tk.Entry(signup_window, show="*")
    password_entry.pack(pady=5)

    tk.Label(signup_window, text="Security Question", bg="white").pack()
    question_entry = tk.Entry(signup_window)
    question_entry.insert(0, "What is your pet's name?")  # default question
    question_entry.pack(pady=5)

    tk.Label(signup_window, text="Security Answer", bg="white").pack()
    answer_entry = tk.Entry(signup_window)
    answer_entry.pack(pady=5)

    # Register button
    tk.Button(signup_window, text="Register", command=register_student, bg="#d1e7dd").pack(pady=15)

