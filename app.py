from tkinter import *
from tkinter import ttk, messagebox
import student_service as service

root = Tk()
root.title("Academic Record Manager")
root.geometry("1200x650")
root.configure(bg="#0f172a")

# ---------------- STYLE ----------------
style = ttk.Style()
style.theme_use("default")

style.configure(
    "Treeview",
    background="#020617",
    foreground="white",
    rowheight=30,
    fieldbackground="#020617",
    bordercolor="#020617",
    borderwidth=0
)
style.map("Treeview", background=[("selected", "#2563eb")])

style.configure(
    "Treeview.Heading",
    background="#020617",
    foreground="#38bdf8",
    font=("Segoe UI", 11, "bold")
)

style.configure(
    "TButton",
    font=("Segoe UI", 10, "bold"),
    padding=8
)

# ---------------- SIDEBAR ----------------
sidebar = Frame(root, bg="#020617", width=240)
sidebar.pack(side=LEFT, fill=Y)

Label(
    sidebar,
    text="Academic Record Manager",
    bg="#020617",
    fg="#38bdf8",
    font=("Segoe UI", 20, "bold")
).pack(pady=(30, 5))

Label(
    sidebar,
    text="Student Management",
    bg="#020617",
    fg="#94a3b8",
    font=("Segoe UI", 10)
).pack()

Label(
    sidebar,
    text="──────────────",
    bg="#020617",
    fg="#1e293b"
).pack(pady=20)

Label(
    sidebar,
    text="Dashboard",
    bg="#020617",
    fg="white",
    font=("Segoe UI", 12, "bold")
).pack(anchor="w", padx=30)

# ---------------- MAIN AREA ----------------
main = Frame(root, bg="#0f172a")
main.pack(expand=True, fill=BOTH)

# ---------------- HEADER ----------------
header = Frame(main, bg="#020617", height=70)
header.pack(fill=X)

Label(
    header,
    text="Student Dashboard",
    bg="#020617",
    fg="white",
    font=("Segoe UI", 18, "bold")
).pack(side=LEFT, padx=25)

# ---------------- FORM CARD ----------------
card = Frame(main, bg="#020617")
card.pack(padx=25, pady=20, anchor="w")

Label(
    card,
    text="Student Details",
    bg="#020617",
    fg="#38bdf8",
    font=("Segoe UI", 14, "bold")
).grid(row=0, column=0, columnspan=2, sticky="w", pady=(10, 15))

def field(label, row):
    Label(
        card,
        text=label,
        bg="#020617",
        fg="#cbd5f5",
        font=("Segoe UI", 10)
    ).grid(row=row, column=0, sticky="w", pady=6)
    e = Entry(card, width=35, font=("Segoe UI", 10))
    e.grid(row=row, column=1, padx=15)
    return e

name_entry = field("Student Name", 1)
course_entry = field("Course", 2)
email_entry = field("Email", 3)

# ---------------- FUNCTIONS ----------------
def clear():
    for e in (name_entry, course_entry, email_entry):
        e.delete(0, END)

def add():
    if not name_entry.get():
        messagebox.showwarning("Validation", "Student name is required")
        return
    service.add_student(
        name_entry.get(),
        course_entry.get(),
        email_entry.get()
    )
    load_table()
    clear()

def delete():
    selected = table.focus()
    if not selected:
        return
    sid = table.item(selected)["values"][0]
    service.delete_student(sid)
    load_table()

def load_table():
    table.delete(*table.get_children())
    for row in service.fetch_students():
        table.insert("", END, values=row)

# ---------------- BUTTONS ----------------
btn_frame = Frame(card, bg="#020617")
btn_frame.grid(row=4, column=0, columnspan=2, pady=15)

ttk.Button(btn_frame, text="Add Student", command=add).grid(row=0, column=0, padx=6)
ttk.Button(btn_frame, text="Delete Selected", command=delete).grid(row=0, column=1, padx=6)
ttk.Button(btn_frame, text="Clear", command=clear).grid(row=0, column=2, padx=6)

# ---------------- TABLE ----------------
table_frame = Frame(main, bg="#020617")
table_frame.pack(fill=BOTH, expand=True, padx=25, pady=(0, 20))

table = ttk.Treeview(
    table_frame,
    columns=("ID", "Name", "Course", "Email"),
    show="headings"
)

for col in ("ID", "Name", "Course", "Email"):
    table.heading(col, text=col)

table.column("ID", width=60, anchor=CENTER)
table.column("Name", width=220)
table.column("Course", width=180)
table.column("Email", width=260)

table.pack(fill=BOTH, expand=True)

# ---------------- STATUS BAR ----------------
status = Label(
    root,
    text="Ready",
    bg="#020617",
    fg="#94a3b8",
    anchor="w",
    padx=15
)
status.pack(side=BOTTOM, fill=X)

load_table()
root.mainloop()
