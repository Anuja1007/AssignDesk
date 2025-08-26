import tkinter as tk
from teacher_signup import teacher_signup
from teacher_login import teacher_login
from student_signup import student_signup
from student_login import student_login

def main():
    root = tk.Tk()
    root.title("Assignment Management System")
    root.geometry("800x500")
    root.configure(bg="white")

    title = tk.Label(root, text="👋 Welcome", font=("Arial", 26, "bold"), bg="white", fg="#006666")
    title.pack(pady=20)

    # Main layout frame
    frame = tk.Frame(root, bg="white")
    frame.pack(expand=True)

    # Left (Teacher)
    teacher_frame = tk.Frame(frame, bg="white")
    teacher_frame.grid(row=0, column=0, padx=60)

    tk.Label(teacher_frame, text="🧑‍🏫 Teacher", font=("Arial", 20, "bold"), bg="white", fg="#004d4d").pack(pady=10)
    tk.Button(teacher_frame, text="📝 Signup", width=15, command=teacher_signup, bg="#ccf2f4").pack(pady=5)
    tk.Button(teacher_frame, text="🔐 Login", width=15, command=teacher_login, bg="#ccf2f4").pack(pady=5)

    # Right (Student)
    student_frame = tk.Frame(frame, bg="white")
    student_frame.grid(row=0, column=1, padx=60)

    tk.Label(student_frame, text="🎓 Student", font=("Arial", 20, "bold"), bg="white", fg="#004d4d").pack(pady=10)
    tk.Button(student_frame, text="📝 Signup", width=15, command=student_signup, bg="#d1e7dd").pack(pady=5)
    tk.Button(student_frame, text="🔐 Login", width=15, command=student_login, bg="#d1e7dd").pack(pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
