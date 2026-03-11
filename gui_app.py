"""Tkinter GUI for the Student Grade Management System.

This GUI showcases the same DSA operations used by the CLI.
"""

from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk
from typing import Dict, List

from student_manager import GRADE_ORDER, StudentGradeManager


class StudentGradeGUI:
    """Dark-themed GUI that maps each feature to a DSA operation."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Student Grade Management System - DSA Demo")
        self.root.geometry("1240x700")
        self.root.minsize(1100, 620)

        # Core data manager: list of dict records + manual algorithms.
        self.manager = StudentGradeManager()
        self.manager.load_demo_data()

        self.status_text = tk.StringVar(value="Ready. Demo data loaded.")

        self._configure_styles()
        self._build_layout()
        self.view_all_students()

    def _configure_styles(self) -> None:
        """Configure dark ttk theme and grade color tags."""
        self.root.configure(bg="#12151c")

        style = ttk.Style()
        style.theme_use("clam")

        style.configure("App.TFrame", background="#12151c")
        style.configure("Card.TFrame", background="#1a1f2b")
        style.configure("Title.TLabel", background="#1a1f2b", foreground="#f5f7ff", font=("Helvetica", 14, "bold"))
        style.configure("Text.TLabel", background="#1a1f2b", foreground="#d6d9e6", font=("Helvetica", 10))
        style.configure("Status.TLabel", background="#0f1218", foreground="#7cc8ff", font=("Helvetica", 10, "bold"))

        style.configure(
            "Treeview",
            background="#0f1420",
            foreground="#e8ebf5",
            fieldbackground="#0f1420",
            rowheight=30,
            bordercolor="#2d3445",
            borderwidth=1,
            font=("Helvetica", 10),
        )
        style.configure(
            "Treeview.Heading",
            background="#20293a",
            foreground="#ffffff",
            font=("Helvetica", 10, "bold"),
            bordercolor="#2d3445",
            borderwidth=1,
        )
        style.map("Treeview.Heading", background=[("active", "#2a3550")])

        style.configure("Action.TButton", font=("Helvetica", 10, "bold"), padding=6)

    def _build_layout(self) -> None:
        """Create sidebar + main table + status bar layout."""
        container = ttk.Frame(self.root, style="App.TFrame", padding=12)
        container.pack(fill="both", expand=True)

        sidebar = ttk.Frame(container, style="Card.TFrame", padding=14)
        sidebar.pack(side="left", fill="y", padx=(0, 12))

        main_area = ttk.Frame(container, style="Card.TFrame", padding=12)
        main_area.pack(side="right", fill="both", expand=True)

        self._build_sidebar(sidebar)
        self._build_table(main_area)
        self._build_status_bar(main_area)

    def _build_sidebar(self, parent: ttk.Frame) -> None:
        """Build input controls and action buttons."""
        ttk.Label(parent, text="Controls", style="Title.TLabel").pack(anchor="w", pady=(0, 12))

        ttk.Label(parent, text="Student Name", style="Text.TLabel").pack(anchor="w")
        self.name_entry = tk.Entry(parent, bg="#0f1420", fg="#f2f4fb", insertbackground="#f2f4fb", relief="flat")
        self.name_entry.pack(fill="x", pady=(4, 10))

        ttk.Label(parent, text="Subject Marks (comma-separated)", style="Text.TLabel").pack(anchor="w")
        self.marks_entry = tk.Entry(parent, bg="#0f1420", fg="#f2f4fb", insertbackground="#f2f4fb", relief="flat")
        self.marks_entry.pack(fill="x", pady=(4, 10))

        ttk.Button(parent, text="Add Student", style="Action.TButton", command=self.add_student).pack(fill="x", pady=(0, 12))

        ttk.Label(parent, text="Student ID (for update/delete)", style="Text.TLabel").pack(anchor="w")
        self.id_entry = tk.Entry(parent, bg="#0f1420", fg="#f2f4fb", insertbackground="#f2f4fb", relief="flat")
        self.id_entry.pack(fill="x", pady=(4, 10))

        ttk.Button(parent, text="Update Marks", style="Action.TButton", command=self.update_student_marks).pack(fill="x", pady=(0, 6))
        ttk.Button(parent, text="Delete by ID", style="Action.TButton", command=self.delete_student).pack(fill="x", pady=(0, 12))

        ttk.Label(parent, text="Search Name (partial)", style="Text.TLabel").pack(anchor="w")
        self.search_name_entry = tk.Entry(parent, bg="#0f1420", fg="#f2f4fb", insertbackground="#f2f4fb", relief="flat")
        self.search_name_entry.pack(fill="x", pady=(4, 10))

        ttk.Button(parent, text="Search by Name", style="Action.TButton", command=self.search_by_name).pack(fill="x", pady=(0, 12))

        ttk.Label(parent, text="Search Average (exact)", style="Text.TLabel").pack(anchor="w")
        self.search_average_entry = tk.Entry(parent, bg="#0f1420", fg="#f2f4fb", insertbackground="#f2f4fb", relief="flat")
        self.search_average_entry.pack(fill="x", pady=(4, 10))

        ttk.Button(parent, text="Search by Average", style="Action.TButton", command=self.search_by_average).pack(fill="x", pady=(0, 12))

        ttk.Button(parent, text="View All", style="Action.TButton", command=self.view_all_students).pack(fill="x", pady=(0, 6))
        ttk.Button(parent, text="Rank Asc (Bubble Sort)", style="Action.TButton", command=self.rank_ascending).pack(fill="x", pady=(0, 6))
        ttk.Button(parent, text="Rank Desc (Bubble Sort)", style="Action.TButton", command=self.rank_descending).pack(fill="x", pady=(0, 6))
        ttk.Button(parent, text="Show Statistics", style="Action.TButton", command=self.show_statistics).pack(fill="x", pady=(0, 8))

        ttk.Label(parent, text="Grade Color Guide", style="Title.TLabel").pack(anchor="w", pady=(10, 8))
        guide_text = (
            "A+: Bright Green\n"
            "A : Green\n"
            "B : Yellow\n"
            "C : Orange\n"
            "D : Dark Orange\n"
            "F : Red"
        )
        ttk.Label(parent, text=guide_text, style="Text.TLabel", justify="left").pack(anchor="w")

    def _build_table(self, parent: ttk.Frame) -> None:
        """Build main student table using ttk.Treeview."""
        ttk.Label(parent, text="Student Records", style="Title.TLabel").pack(anchor="w", pady=(0, 8))

        columns = ("id", "name", "marks", "average", "grade")
        self.tree = ttk.Treeview(parent, columns=columns, show="headings")

        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("marks", text="Marks")
        self.tree.heading("average", text="Average")
        self.tree.heading("grade", text="Grade")

        self.tree.column("id", width=70, anchor="center")
        self.tree.column("name", width=240)
        self.tree.column("marks", width=360)
        self.tree.column("average", width=120, anchor="center")
        self.tree.column("grade", width=120, anchor="center")

        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Grade-based row tags simulate color-coded grade badges.
        self.tree.tag_configure("A+", foreground="#00e676")
        self.tree.tag_configure("A", foreground="#66ff99")
        self.tree.tag_configure("B", foreground="#ffe082")
        self.tree.tag_configure("C", foreground="#ffb74d")
        self.tree.tag_configure("D", foreground="#ff8a65")
        self.tree.tag_configure("F", foreground="#ff5252")

    def _build_status_bar(self, parent: ttk.Frame) -> None:
        """Build operation status bar to highlight DSA operations used."""
        status_container = ttk.Frame(parent, style="App.TFrame", padding=(0, 8, 0, 0))
        status_container.pack(fill="x", side="bottom")
        ttk.Label(status_container, textvariable=self.status_text, style="Status.TLabel").pack(fill="x")

    def _parse_marks(self, raw_marks: str) -> List[float]:
        """Parse and validate comma-separated marks input.

        Time Complexity: O(m)
        Space Complexity: O(m)
        """
        values = raw_marks.split(",")
        marks: List[float] = []

        for value in values:
            stripped = value.strip()
            if stripped == "":
                continue
            mark = float(stripped)
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100.")
            marks.append(mark)

        if not marks:
            raise ValueError("Please provide at least one mark.")

        return marks

    def _format_marks(self, marks: List[float]) -> str:
        """Format marks list for table display."""
        return ", ".join(str(int(mark)) if float(mark).is_integer() else f"{mark:.2f}" for mark in marks)

    def _refresh_table(self, students: List[Dict]) -> None:
        """Refresh tree rows with current list of student dictionaries.

        Time Complexity: O(n)
        Space Complexity: O(1) extra
        """
        for item in self.tree.get_children():
            self.tree.delete(item)

        for student in students:
            self.tree.insert(
                "",
                "end",
                values=(
                    student["id"],
                    student["name"],
                    self._format_marks(student["marks"]),
                    f"{student['average']:.2f}",
                    f"[{student['grade']}]",
                ),
                tags=(student["grade"],),
            )

    def _set_status(self, message: str) -> None:
        """Update status bar text."""
        self.status_text.set(message)

    def add_student(self) -> None:
        """Add student using array append + hash-map record insertion.

        DSA operation: Dynamic Array append (amortized O(1)).
        """
        try:
            name = self.name_entry.get().strip()
            if not name:
                raise ValueError("Student name is required.")

            marks = self._parse_marks(self.marks_entry.get())
            student = self.manager.add_student(name, marks)

            self.view_all_students()
            self._set_status(
                f"DSA Used: Array Append + Hash Map Record Insert | Added ID {student['id']} ({student['name']})"
            )
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def view_all_students(self) -> None:
        """Display all records.

        DSA operation: Linear traversal O(n).
        """
        students = self.manager.get_all_students()
        self._refresh_table(students)
        self._set_status("DSA Used: Linear Traversal O(n) to render all student records")

    def rank_ascending(self) -> None:
        """Rank by average in ascending order.

        DSA operation: Bubble Sort O(n^2), O(1) swap space.
        """
        ranked, swap_steps = self.manager.bubble_sort_students(descending=False, show_steps=True)
        self._refresh_table(ranked)
        self._set_status(
            f"DSA Used: Bubble Sort O(n^2) Ascending | Swaps: {len(swap_steps)}"
        )

    def rank_descending(self) -> None:
        """Rank by average in descending order.

        DSA operation: Bubble Sort O(n^2), O(1) swap space.
        """
        ranked, swap_steps = self.manager.bubble_sort_students(descending=True, show_steps=True)
        self._refresh_table(ranked)
        self._set_status(
            f"DSA Used: Bubble Sort O(n^2) Descending | Swaps: {len(swap_steps)}"
        )

    def search_by_name(self) -> None:
        """Search students by partial name.

        DSA operation: Linear Search O(n).
        """
        query = self.search_name_entry.get().strip()
        results = self.manager.linear_search_by_name(query)
        self._refresh_table(results)
        self._set_status(
            f"DSA Used: Linear Search O(n) | Query: '{query}' | Matches: {len(results)}"
        )

    def search_by_average(self) -> None:
        """Search students by exact average.

        DSA operation: Bubble Sort + Binary Search.
        """
        try:
            target = float(self.search_average_entry.get().strip())
            results = self.manager.binary_search_by_average(target)
            self._refresh_table(results)
            self._set_status(
                f"DSA Used: Bubble Sort O(n^2) + Binary Search O(log n) | Target Avg: {target:.2f} | Matches: {len(results)}"
            )
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid numeric average.")

    def update_student_marks(self) -> None:
        """Update marks and recompute average + grade.

        DSA operation: Linear Search for ID in unsorted list.
        """
        try:
            student_id = int(self.id_entry.get().strip())
            new_marks = self._parse_marks(self.marks_entry.get())
            updated = self.manager.update_student_marks(student_id, new_marks)

            if not updated:
                messagebox.showinfo("Not Found", f"Student ID {student_id} not found.")
                return

            self.view_all_students()
            self._set_status(
                f"DSA Used: Linear Search O(n) + Update | Updated ID {student_id} -> Avg {updated['average']:.2f}, Grade {updated['grade']}"
            )
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))

    def delete_student(self) -> None:
        """Delete record by ID.

        DSA operation: Linear Search + array deletion shift.
        """
        try:
            student_id = int(self.id_entry.get().strip())
            deleted = self.manager.delete_student_by_id(student_id)

            if not deleted:
                messagebox.showinfo("Not Found", f"Student ID {student_id} not found.")
                return

            self.view_all_students()
            self._set_status(
                f"DSA Used: Linear Search O(n) + Array Deletion Shift | Deleted ID {student_id}"
            )
        except ValueError:
            messagebox.showerror("Invalid Input", "Enter a valid integer student ID.")

    def show_statistics(self) -> None:
        """Show single-pass class statistics and grade distribution.

        DSA operation: Single-pass O(n) aggregation.
        """
        stats = self.manager.get_statistics()

        highest = stats["highest_scorer"]
        lowest = stats["lowest_scorer"]

        highest_line = "N/A"
        lowest_line = "N/A"

        if highest:
            highest_line = (
                f"{highest['name']} (ID: {highest['id']}, Avg: {highest['average']:.2f}, Grade: {highest['grade']})"
            )
        if lowest:
            lowest_line = (
                f"{lowest['name']} (ID: {lowest['id']}, Avg: {lowest['average']:.2f}, Grade: {lowest['grade']})"
            )

        breakdown_lines = []
        for grade in GRADE_ORDER:
            breakdown_lines.append(f"{grade}: {stats['grade_breakdown'][grade]}")

        summary = (
            f"Total Students : {stats['total_students']}\n"
            f"Class Average  : {stats['class_average']:.2f}\n"
            f"Highest Scorer : {highest_line}\n"
            f"Lowest Scorer  : {lowest_line}\n\n"
            "Grade Breakdown:\n"
            + "\n".join(breakdown_lines)
        )

        messagebox.showinfo("Class Statistics", summary)
        self._set_status("DSA Used: Single-Pass O(n) Statistics + Hash Map Grade Counters")


def run_gui() -> None:
    """Entry point for GUI mode."""
    root = tk.Tk()
    StudentGradeGUI(root)
    root.mainloop()


if __name__ == "__main__":
    run_gui()
