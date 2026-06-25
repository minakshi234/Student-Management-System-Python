import tkinter as tk
from tkinter import ttk, messagebox
from database import *

class Dashboard:

    def __init__(self, root):

        self.root = root

        self.root.title("Student Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg="#1e293b")

        self.selected_id = None

        self.create_widgets()
        self.load_students()

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="🎓 Student Management Dashboard",
            font=("Segoe UI", 22, "bold"),
            bg="#1e293b",
            fg="white"
        )
        title.pack(pady=15)

        self.total_label = tk.Label(
            self.root,
            text="Total Students: 0",
            font=("Segoe UI", 12, "bold"),
            bg="#1e293b",
            fg="#38bdf8"
        )
        self.total_label.pack()

        form_frame = tk.Frame(
            self.root,
            bg="#334155",
            padx=15,
            pady=15
        )
        form_frame.pack(fill="x", padx=15, pady=10)

        # Name
        tk.Label(
            form_frame,
            text="Name",
            bg="#334155",
            fg="white"
        ).grid(row=0, column=0, padx=10, pady=5)

        self.name_entry = tk.Entry(form_frame, width=30)
        self.name_entry.grid(row=0, column=1)

        # Age
        tk.Label(
            form_frame,
            text="Age",
            bg="#334155",
            fg="white"
        ).grid(row=0, column=2, padx=10)

        self.age_entry = tk.Entry(form_frame, width=20)
        self.age_entry.grid(row=0, column=3)

        # Gender
        tk.Label(
            form_frame,
            text="Gender",
            bg="#334155",
            fg="white"
        ).grid(row=1, column=0, padx=10)

        self.gender_combo = ttk.Combobox(
            form_frame,
            values=["Male", "Female", "Other"],
            width=27
        )
        self.gender_combo.grid(row=1, column=1)

        # Course
        tk.Label(
            form_frame,
            text="Course",
            bg="#334155",
            fg="white"
        ).grid(row=1, column=2)

        self.course_entry = tk.Entry(form_frame, width=20)
        self.course_entry.grid(row=1, column=3)

        # Email
        tk.Label(
            form_frame,
            text="Email",
            bg="#334155",
            fg="white"
        ).grid(row=2, column=0)

        self.email_entry = tk.Entry(form_frame, width=30)
        self.email_entry.grid(row=2, column=1)

        # Phone
        tk.Label(
            form_frame,
            text="Phone",
            bg="#334155",
            fg="white"
        ).grid(row=2, column=2)

        self.phone_entry = tk.Entry(form_frame, width=20)
        self.phone_entry.grid(row=2, column=3)

        # Buttons
        button_frame = tk.Frame(
            self.root,
            bg="#1e293b"
        )
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Add",
            bg="#2563eb",
            fg="white",
            width=12,
            command=self.add_student
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Update",
            bg="#16a34a",
            fg="white",
            width=12,
            command=self.update_student
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            bg="#dc2626",
            fg="white",
            width=12,
            command=self.delete_student
        ).grid(row=0, column=2, padx=5)

        tk.Button(
            button_frame,
            text="Search",
            bg="#f59e0b",
            fg="white",
            width=12,
            command=self.search_student
        ).grid(row=0, column=3, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            bg="#64748b",
            fg="white",
            width=12,
            command=self.clear_fields
        ).grid(row=0, column=4, padx=5)

        tk.Button(
            button_frame,
            text="Refresh",
            bg="#7c3aed",
            fg="white",
            width=12,
            command=self.load_students
        ).grid(row=0, column=5, padx=5)

        # Table
        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        self.tree = ttk.Treeview(
            table_frame,
            columns=(
                "ID",
                "Name",
                "Age",
                "Gender",
                "Course",
                "Email",
                "Phone"
            ),
            show="headings"
        )

        columns = [
            "ID",
            "Name",
            "Age",
            "Gender",
            "Course",
            "Email",
            "Phone"
        ]

        for col in columns:
            self.tree.heading(col, text=col)

        self.tree.pack(
            fill="both",
            expand=True
        )

        self.tree.bind(
            "<ButtonRelease-1>",
            self.select_student
        )

    def load_students(self):

        for row in self.tree.get_children():
            self.tree.delete(row)

        students = get_all_students()

        for student in students:
            self.tree.insert(
                "",
                tk.END,
                values=student
            )

        self.total_label.config(
            text=f"Total Students: {get_total_students()}"
        )

    def clear_fields(self):

        self.selected_id = None

        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.gender_combo.set("")

    def add_student(self):

        if self.name_entry.get() == "":
            messagebox.showerror(
                "Error",
                "Name is required"
            )
            return

        add_student(
            self.name_entry.get(),
            self.age_entry.get(),
            self.gender_combo.get(),
            self.course_entry.get(),
            self.email_entry.get(),
            self.phone_entry.get()
        )

        self.load_students()
        self.clear_fields()

    def select_student(self, event):

        selected = self.tree.focus()

        if not selected:
            return

        values = self.tree.item(
            selected,
            "values"
        )

        self.selected_id = values[0]

        self.clear_fields()

        self.selected_id = values[0]

        self.name_entry.insert(0, values[1])
        self.age_entry.insert(0, values[2])
        self.gender_combo.set(values[3])
        self.course_entry.insert(0, values[4])
        self.email_entry.insert(0, values[5])
        self.phone_entry.insert(0, values[6])

    def update_student(self):

        if not self.selected_id:
            return

        update_student(
            self.selected_id,
            self.name_entry.get(),
            self.age_entry.get(),
            self.gender_combo.get(),
            self.course_entry.get(),
            self.email_entry.get(),
            self.phone_entry.get()
        )

        self.load_students()

    def delete_student(self):

        if not self.selected_id:
            return

        delete_student(self.selected_id)

        self.load_students()
        self.clear_fields()

    def search_student(self):

        keyword = self.name_entry.get()

        results = search_student(keyword)

        for row in self.tree.get_children():
            self.tree.delete(row)

        for student in results:
            self.tree.insert(
                "",
                tk.END,
                values=student
            )