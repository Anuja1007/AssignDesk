import tkinter as tk
from tkinter import messagebox, filedialog, ttk
from tkcalendar import DateEntry
from db import get_connection
import shutil
import os

def teacher_dashboard(teacher_id):
    def create_assignment():
        title = entry_title.get()
        description = entry_description.get("1.0", tk.END).strip()
        due_date = date_entry.get_date()

        if not title or not description:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO assignments (title, description, due_date, teacher_id)
                VALUES (%s, %s, %s, %s)
            """, (title, description, due_date, teacher_id))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Assignment created successfully!")
            entry_title.delete(0, tk.END)
            entry_description.delete("1.0", tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def open_submission_window():
        submission_win = tk.Toplevel()
        submission_win.title("📤 Student Submissions")
        submission_win.geometry("900x400")
        submission_win.config(bg="white")

        tree = ttk.Treeview(submission_win, columns=('Sub ID', 'Assignment', 'Student', 'File', 'Date', 'Marks'), show='headings')
        tree.pack(fill=tk.BOTH, expand=True)

        for col in ('Sub ID', 'Assignment', 'Student', 'File', 'Date', 'Marks'):
            tree.heading(col, text=col)
            tree.column(col, width=140)

        def load_submissions():
            try:
                conn = get_connection()
                cursor = conn.cursor(dictionary=True)
                cursor.execute("""
                    SELECT s.submission_id, a.title AS assignment, u.name AS student,
                           s.file_path, s.submitted_on, s.marks
                    FROM submissions s
                    JOIN assignments a ON s.assignment_id = a.assignment_id
                    JOIN users u ON s.student_id = u.user_id
                    WHERE a.teacher_id = %s
                """, (teacher_id,))
                rows = cursor.fetchall()
                conn.close()

                for row in rows:
                    tree.insert('', tk.END, values=(
                        row['submission_id'], row['assignment'], row['student'],
                        row['file_path'], row['submitted_on'], row['marks'] or "Not graded"
                    ))
            except Exception as e:
                messagebox.showerror("Error", str(e))

        def grade_selected():
            selected = tree.focus()
            if not selected:
                messagebox.showwarning("Select", "Please select a submission.")
                return

            sub_id = tree.item(selected)['values'][0]

            def save_marks():
                try:
                    marks = int(entry_marks.get())
                    conn = get_connection()
                    cursor = conn.cursor()
                    cursor.execute("UPDATE submissions SET marks = %s WHERE submission_id = %s", (marks, sub_id))
                    conn.commit()
                    conn.close()
                    messagebox.showinfo("Success", "Marks updated.")
                    grade_win.destroy()
                    tree.delete(*tree.get_children())
                    load_submissions()
                except:
                    messagebox.showerror("Error", "Invalid marks or DB issue.")

            grade_win = tk.Toplevel()
            grade_win.title("Give Marks")
            tk.Label(grade_win, text="Enter Marks (0-100):").pack(pady=10)
            entry_marks = tk.Entry(grade_win)
            entry_marks.pack(pady=5)
            tk.Button(grade_win, text="Submit", command=save_marks).pack(pady=10)

        def download_selected():
            selected = tree.focus()
            if not selected:
                messagebox.showwarning("Select", "Please select a submission.")
                return

            file_path = tree.item(selected)['values'][3]

            if not os.path.exists(file_path):
                messagebox.showerror("Error", f"File not found:\n{file_path}")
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

        load_submissions()

        btn_frame = tk.Frame(submission_win, bg="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="📝 Grade Selected", command=grade_selected, bg="orange", fg="white").pack(side="left", padx=10)
        tk.Button(btn_frame, text="⬇️ Download Submission", command=download_selected, bg="#4CAF50", fg="white").pack(side="left", padx=10)

    # GUI for Teacher Dashboard
    window = tk.Tk()
    window.title("Teacher Dashboard")
    window.geometry("500x480")
    window.configure(bg="white")

    tk.Label(window, text="👩‍🏫 Teacher Dashboard", font=("Arial", 16), bg="white").pack(pady=10)

    tk.Label(window, text="Assignment Title", bg="white").pack()
    entry_title = tk.Entry(window, width=50)
    entry_title.pack()

    tk.Label(window, text="Description", bg="white").pack()
    entry_description = tk.Text(window, height=5, width=50)
    entry_description.pack()

    tk.Label(window, text="Due Date", bg="white").pack()
    date_entry = DateEntry(window, width=20)
    date_entry.pack(pady=5)

    tk.Button(window, text="Create Assignment", command=create_assignment, bg="#4CAF50", fg="white").pack(pady=10)
    tk.Button(window, text="📤 Check Submissions", command=open_submission_window, bg="#2196F3", fg="white").pack(pady=5)

    window.mainloop()
