import tkinter as tk
from tkinter import ttk, messagebox
import csv, os
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data")
os.makedirs(DATA, exist_ok=True)

FILES = {
    "users": ["id", "name", "role", "username", "password"],
    "tasks": ["id", "title", "description", "deadline", "teacher"],
    "submissions": ["id", "task_id", "student", "work", "status", "feedback"]
}

def ensure_files():
    for name, headers in FILES.items():
        path = os.path.join(DATA, name + ".csv")
        if not os.path.exists(path):
            with open(path, "w", newline="", encoding="utf-8") as f:
                csv.DictWriter(f, fieldnames=headers).writeheader()
    users = read_rows("users")
    if not users:
        write_rows("users", [
            {"id":"1","name":"Demo Teacher","role":"Teacher","username":"teacher","password":"teacher123"},
            {"id":"2","name":"Demo Student","role":"Student","username":"student","password":"student123"}
        ])

def read_rows(name):
    path = os.path.join(DATA, name + ".csv")
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def write_rows(name, rows):
    with open(os.path.join(DATA, name + ".csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FILES[name])
        writer.writeheader()
        writer.writerows(rows)

def next_id(rows):
    return str(max([int(r["id"]) for r in rows], default=0) + 1)

class STSMS:
    def __init__(self, root):
        self.root = root
        self.root.title("STSMS - Simple Demo")
        self.root.geometry("950x620")
        self.root.minsize(820, 540)
        self.root.configure(bg="#f3f6fb")
        self.user = None
        self.style = ttk.Style()
        try: self.style.theme_use("clam")
        except tk.TclError: pass
        self.style.configure("TButton", padding=7)
        self.style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        ensure_files()
        self.login_screen()

    def clear(self):
        for w in self.root.winfo_children(): w.destroy()

    def heading(self, parent, title, subtitle=""):
        tk.Label(parent, text=title, font=("Segoe UI", 22, "bold"), bg="#f3f6fb", fg="#14213d").pack(anchor="w")
        if subtitle:
            tk.Label(parent, text=subtitle, font=("Segoe UI", 10), bg="#f3f6fb", fg="#64748b").pack(anchor="w", pady=(3, 15))

    def login_screen(self):
        self.clear()
        outer = tk.Frame(self.root, bg="#f3f6fb")
        outer.pack(expand=True, fill="both")
        card = tk.Frame(outer, bg="white", padx=38, pady=32, highlightbackground="#dbe3ef", highlightthickness=1)
        card.place(relx=.5, rely=.5, anchor="center", width=420, height=440)
        tk.Label(card, text="STSMS", font=("Segoe UI", 27, "bold"), bg="white", fg="#12315a").pack(pady=(8, 2))
        tk.Label(card, text="Student Task & Submission Management", font=("Segoe UI", 9), bg="white", fg="#64748b").pack(pady=(0, 25))
        tk.Label(card, text="Username", bg="white", fg="#334155").pack(anchor="w")
        self.username = ttk.Entry(card, width=38)
        self.username.pack(fill="x", pady=(5, 14))
        tk.Label(card, text="Password", bg="white", fg="#334155").pack(anchor="w")
        self.password = ttk.Entry(card, show="*", width=38)
        self.password.pack(fill="x", pady=(5, 18))
        ttk.Button(card, text="Sign in", command=self.login).pack(fill="x")
        tk.Label(card, text="DEMO ACCOUNTS", font=("Segoe UI", 9, "bold"), bg="white", fg="#64748b").pack(pady=(22, 5))
        tk.Label(card, text="Teacher: teacher / teacher123\nStudent: student / student123", justify="center", bg="white", fg="#475569", font=("Segoe UI", 9)).pack()
        self.password.bind("<Return>", lambda e: self.login())
        self.username.focus_set()

    def login(self):
        username, password = self.username.get().strip(), self.password.get()
        match = next((u for u in read_rows("users") if u["username"] == username and u["password"] == password), None)
        if not match:
            messagebox.showerror("Login failed", "Incorrect username or password.")
            return
        self.user = match
        self.dashboard()

    def dashboard(self):
        self.clear()
        top = tk.Frame(self.root, bg="#12315a", padx=22, pady=14)
        top.pack(fill="x")
        tk.Label(top, text="STSMS", bg="#12315a", fg="white", font=("Segoe UI", 18, "bold")).pack(side="left")
        tk.Label(top, text=f'{self.user["name"]}  •  {self.user["role"]}', bg="#12315a", fg="#dbeafe", font=("Segoe UI", 10)).pack(side="left", padx=22)
        ttk.Button(top, text="Log out", command=self.login_screen).pack(side="right")
        self.body = tk.Frame(self.root, bg="#f3f6fb", padx=25, pady=22)
        self.body.pack(fill="both", expand=True)
        if self.user["role"] == "Teacher": self.teacher_dashboard()
        else: self.student_dashboard()

    def make_table(self, parent, columns, headings, height=10):
        frame = tk.Frame(parent, bg="#f3f6fb")
        frame.pack(fill="both", expand=True, pady=8)
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=height)
        for col, heading in zip(columns, headings):
            tree.heading(col, text=heading)
            tree.column(col, width=130, anchor="w")
        y = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=y.set)
        tree.pack(side="left", fill="both", expand=True)
        y.pack(side="right", fill="y")
        return tree

    def teacher_dashboard(self):
        self.heading(self.body, "Teacher Dashboard", "Create tasks, review submissions, and provide feedback.")
        tabs = ttk.Notebook(self.body)
        tabs.pack(fill="both", expand=True)
        create = tk.Frame(tabs, bg="#f3f6fb", padx=15, pady=15)
        review = tk.Frame(tabs, bg="#f3f6fb", padx=15, pady=15)
        tabs.add(create, text="Create Task")
        tabs.add(review, text="Review Submissions")
        tk.Label(create, text="Task title", bg="#f3f6fb").pack(anchor="w")
        title = ttk.Entry(create)
        title.pack(fill="x", pady=(3, 12))
        tk.Label(create, text="Description / instructions", bg="#f3f6fb").pack(anchor="w")
        desc = tk.Text(create, height=6, font=("Segoe UI", 10))
        desc.pack(fill="x", pady=(3, 12))
        tk.Label(create, text="Deadline (YYYY-MM-DD)", bg="#f3f6fb").pack(anchor="w")
        deadline = ttk.Entry(create)
        deadline.pack(fill="x", pady=(3, 14))
        deadline.insert(0, date.today().isoformat())
        def save_task():
            t = title.get().strip()
            if not t:
                messagebox.showwarning("Missing title", "Please enter a task title.")
                return
            tasks = read_rows("tasks")
            tasks.append({"id":next_id(tasks), "title":t, "description":desc.get("1.0","end").strip(),
                          "deadline":deadline.get().strip(), "teacher":self.user["name"]})
            write_rows("tasks", tasks)
            title.delete(0, "end"); desc.delete("1.0", "end")
            messagebox.showinfo("Saved", "Task created and saved to the spreadsheet database.")
            self.refresh_teacher_tasks(task_tree)
        ttk.Button(create, text="Create Task", command=save_task).pack(anchor="w")
        tk.Label(create, text="Existing tasks", bg="#f3f6fb", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(18, 0))
        task_tree = self.make_table(create, ("id","title","deadline"), ("ID","Task","Deadline"), height=5)
        self.refresh_teacher_tasks(task_tree)

        tk.Label(review, text="Select a submission, then add feedback.", bg="#f3f6fb").pack(anchor="w")
        self.review_tree = self.make_table(review, ("id","task","student","work","status","feedback"),
                                           ("ID","Task","Student","Work / file name","Status","Feedback"), height=8)
        self.refresh_reviews()
        controls = tk.Frame(review, bg="#f3f6fb")
        controls.pack(fill="x", pady=8)
        tk.Label(controls, text="Feedback:", bg="#f3f6fb").pack(side="left")
        self.feedback_entry = ttk.Entry(controls)
        self.feedback_entry.pack(side="left", fill="x", expand=True, padx=8)
        ttk.Button(controls, text="Save feedback", command=self.save_feedback).pack(side="right")

    def refresh_teacher_tasks(self, tree):
        for x in tree.get_children(): tree.delete(x)
        for t in read_rows("tasks"):
            tree.insert("", "end", values=(t["id"], t["title"], t["deadline"]))

    def refresh_reviews(self):
        for x in self.review_tree.get_children(): self.review_tree.delete(x)
        tasks = {t["id"]:t["title"] for t in read_rows("tasks")}
        for s in read_rows("submissions"):
            self.review_tree.insert("", "end", values=(s["id"], tasks.get(s["task_id"], "Unknown task"),
                s["student"], s["work"], s["status"], s["feedback"]))

    def save_feedback(self):
        selected = self.review_tree.selection()
        if not selected:
            messagebox.showwarning("Select submission", "Select a submission first.")
            return
        sid = str(self.review_tree.item(selected[0], "values")[0])
        rows = read_rows("submissions")
        for r in rows:
            if r["id"] == sid:
                r["feedback"] = self.feedback_entry.get().strip()
                r["status"] = "Reviewed"
        write_rows("submissions", rows)
        self.feedback_entry.delete(0, "end")
        self.refresh_reviews()
        messagebox.showinfo("Saved", "Feedback saved.")

    def student_dashboard(self):
        self.heading(self.body, "Student Dashboard", "View assigned tasks and submit your work.")
        tabs = ttk.Notebook(self.body)
        tabs.pack(fill="both", expand=True)
        tasks_tab = tk.Frame(tabs, bg="#f3f6fb", padx=15, pady=15)
        subs_tab = tk.Frame(tabs, bg="#f3f6fb", padx=15, pady=15)
        tabs.add(tasks_tab, text="Available Tasks")
        tabs.add(subs_tab, text="My Submissions")
        self.task_tree = self.make_table(tasks_tab, ("id","title","description","deadline"), ("ID","Task","Instructions","Deadline"), height=9)
        self.refresh_student_tasks()
        tk.Label(tasks_tab, text="Selected task ID:", bg="#f3f6fb").pack(anchor="w", pady=(8,2))
        self.task_id_entry = ttk.Entry(tasks_tab, width=12)
        self.task_id_entry.pack(anchor="w")
        tk.Label(tasks_tab, text="Work / file name (demo only):", bg="#f3f6fb").pack(anchor="w", pady=(8,2))
        self.work_entry = ttk.Entry(tasks_tab)
        self.work_entry.pack(fill="x")
        ttk.Button(tasks_tab, text="Submit work", command=self.submit_work).pack(anchor="w", pady=10)
        self.sub_tree = self.make_table(subs_tab, ("id","task","work","status","feedback"),
                                        ("ID","Task","Work / file name","Status","Teacher feedback"), height=10)
        self.refresh_student_submissions()

    def refresh_student_tasks(self):
        for x in self.task_tree.get_children(): self.task_tree.delete(x)
        for t in read_rows("tasks"):
            self.task_tree.insert("", "end", values=(t["id"], t["title"], t["description"], t["deadline"]))

    def submit_work(self):
        task_id = self.task_id_entry.get().strip()
        work = self.work_entry.get().strip()
        if not task_id or not work:
            messagebox.showwarning("Missing information", "Enter a task ID and a work/file name.")
            return
        if not any(t["id"] == task_id for t in read_rows("tasks")):
            messagebox.showerror("Task not found", "Enter an existing task ID from the task list.")
            return
        rows = read_rows("submissions")
        rows.append({"id":next_id(rows), "task_id":task_id, "student":self.user["name"],
                     "work":work, "status":"Submitted", "feedback":""})
        write_rows("submissions", rows)
        self.work_entry.delete(0, "end")
        self.refresh_student_submissions()
        messagebox.showinfo("Submitted", "Your demo submission has been recorded.")

    def refresh_student_submissions(self):
        for x in self.sub_tree.get_children(): self.sub_tree.delete(x)
        tasks = {t["id"]:t["title"] for t in read_rows("tasks")}
        for s in read_rows("submissions"):
            if s["student"] == self.user["name"]:
                self.sub_tree.insert("", "end", values=(s["id"], tasks.get(s["task_id"], "Unknown task"),
                    s["work"], s["status"], s["feedback"]))

if __name__ == "__main__":
    root = tk.Tk()
    app = STSMS(root)
    root.mainloop()
