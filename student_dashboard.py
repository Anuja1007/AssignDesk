import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import shutil
from datetime import datetime
from db import get_connection
from view_grades import view_grades  # ✅ Add this import

def student_dashboard(student_id):
    def fetch_assignments():
        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM assignments")
            rows = cursor.fetchall()
            conn.close()
            return rows
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return []

    def submit_assignment_window(assignment_id, title):
        file_path = filedialog.askopenfilename(
            title=f"Select file to submit for '{title}'",
            filetypes=[("PDF files", "*.pdf"), ("Word files", "*.docx"), ("All files", "*.*")]
        )

        if not file_path:
            return  # No file selected

        try:
            if not os.path.exists("submissions"):
                os.makedirs("submissions")

            filename = os.path.basename(file_path)
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            new_filename = f"{assignment_id}_{student_id}_{timestamp}_{filename}"
            save_path = os.path.join("submissions", new_filename)

            shutil.copy(file_path, save_path)

            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO submissions (assignment_id, student_id, submitted_on, file_path)
                VALUES (%s, %s, %s, %s)
            """, (assignment_id, student_id, datetime.now(), save_path))
            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Assignment submitted successfully!")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_submit():
        selected = tree.focus()
        if not selected:
            messagebox.showwarning("Select Assignment", "Please select an assignment first.")
            return
        data = tree.item(selected)['values']
        assignment_id = data[0]
        title = data[1]
        submit_assignment_window(assignment_id, title)

    # GUI setup
    window = tk.Tk()
    window.title("Student Dashboard")
    window.geometry("850x450")
    window.configure(bg="white")

    tk.Label(window, text="🎓 Student Dashboard", font=("Arial", 18, "bold"), bg="white", fg="#006666").pack(pady=10)

    frame = tk.Frame(window, bg="white")
    frame.pack(fill=tk.BOTH, expand=True)

    columns = ('ID', 'Title', 'Description', 'Due Date')
    tree = ttk.Treeview(frame, columns=columns, show='headings')

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=180, anchor="center")

    assignments = fetch_assignments()
    for assignment in assignments:
        tree.insert('', tk.END, values=(
            assignment['assignment_id'],
            assignment['title'],
            assignment['description'],
            assignment['due_date'],
        ))

    tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    btn_frame = tk.Frame(window, bg="white")
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="📤 Submit Assignment", command=on_submit,
              bg="#4CAF50", fg="white", padx=15).pack(side="left", padx=15)

    tk.Button(btn_frame, text="📊 View Grades", command=lambda: view_grades(student_id),
              bg="#9b59b6", fg="white", padx=15).pack(side="left", padx=15)

    window.mainloop()
