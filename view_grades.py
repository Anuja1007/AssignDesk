import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection

def view_grades(student_id):
    win = tk.Toplevel()
    win.title("📊 Your Grades")
    win.geometry("700x400")
    win.configure(bg="white")

    tk.Label(win, text="📚 Submitted Assignments & Grades", font=("Arial", 16, "bold"), bg="white", fg="#004d4d").pack(pady=10)

    tree = ttk.Treeview(win, columns=("Assignment", "Submitted On", "Marks"), show="headings")
    tree.pack(fill="both", expand=True, padx=20, pady=10)

    for col in ("Assignment", "Submitted On", "Marks"):
        tree.heading(col, text=col)
        tree.column(col, anchor="center", width=200)

    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.title, s.submitted_on, s.marks
            FROM submissions s
            JOIN assignments a ON s.assignment_id = a.assignment_id
            WHERE s.student_id = %s
        """, (student_id,))
        rows = cursor.fetchall()
        conn.close()

        for row in rows:
            title, submitted_on, marks = row
            tree.insert("", "end", values=(title, submitted_on, marks if marks is not None else "Not graded"))

    except Exception as e:
        messagebox.showerror("Error", str(e))
