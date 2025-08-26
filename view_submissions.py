import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import mysql.connector
import os
import shutil
from db import get_connection

def view_submissions(assignment_id):
    window = tk.Toplevel()
    window.title("View Submissions")
    window.geometry("900x400")
    window.config(bg="white")

    tk.Label(window, text="📥 Submissions for Assignment", font=("Arial", 16, "bold"), bg="white").pack(pady=10)

    columns = ("submission_id", "student_id", "submitted_on", "file_path", "grade")
    tree = ttk.Treeview(window, columns=columns, show="headings")

    for col in columns:
        tree.heading(col, text=col.replace("_", " ").title())
        tree.column(col, width=150, anchor="center")

    tree.pack(fill="both", expand=True, padx=20)

    def load_submissions():
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT submission_id, student_id, submitted_on, file_path, grade
            FROM submissions
            WHERE assignment_id = %s
        """, (assignment_id,))
        rows = cursor.fetchall()
        for row in rows:
            tree.insert("", "end", values=row)
        conn.close()

    def download_file():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a submission.")
            return

        file_path = tree.item(selected[0])["values"][3]

        if not os.path.exists(file_path):
            messagebox.showerror("File Not Found", f"File does not exist:\n{file_path}")
            return

        save_path = filedialog.asksaveasfilename(
            initialfile=os.path.basename(file_path),
            title="Save Submission As",
            defaultextension=".pdf",
            filetypes=[("All Files", "*.*")]
        )

        if save_path:
            try:
                shutil.copy(file_path, save_path)
                messagebox.showinfo("Downloaded", "File downloaded successfully!")
            except Exception as e:
                messagebox.showerror("Error", str(e))

    def assign_grade():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a submission.")
            return

        sub_id = tree.item(selected[0])["values"][0]

        def save_grade():
            grade = grade_entry.get()
            if not grade:
                messagebox.showerror("Error", "Please enter a grade.")
                return

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("UPDATE submissions SET grade = %s WHERE submission_id = %s", (grade, sub_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Grade updated!")
            grade_window.destroy()
            tree.delete(*tree.get_children())
            load_submissions()

        grade_window = tk.Toplevel(window)
        grade_window.title("Assign Grade")
        grade_window.geometry("250x150")
        grade_window.config(bg="white")

        tk.Label(grade_window, text="Enter Grade", font=("Arial", 12), bg="white").pack(pady=10)
        grade_entry = tk.Entry(grade_window)
        grade_entry.pack(pady=5)
        tk.Button(grade_window, text="Save", command=save_grade, bg="#b6e2d3").pack(pady=10)

    # Buttons
    button_frame = tk.Frame(window, bg="white")
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="⬇️ Download", command=download_file, bg="#ccf2f4").grid(row=0, column=0, padx=10)
    tk.Button(button_frame, text="✅ Grade", command=assign_grade, bg="#d1e7dd").grid(row=0, column=1, padx=10)

    load_submissions()
