"""CLI interface for Student Grade Management System.

Menu operations are intentionally mapped to DSA operations for interview prep.
"""

from __future__ import annotations

from typing import Dict, List

from student_manager import GRADE_ORDER, StudentGradeManager


def print_border(title: str, width: int = 96) -> None:
    """Print a bordered heading for clean terminal output."""
    line = "=" * width
    print(f"\n{line}")
    centered = f" {title} "
    print(centered.center(width, "="))
    print(line)


def parse_marks_input(raw_marks: str) -> List[float]:
    """Parse comma-separated marks string into float list.

    Raises ValueError if format/values are invalid.
    """
    split_values = raw_marks.split(",")
    marks: List[float] = []

    for raw_value in split_values:
        value = raw_value.strip()
        if value == "":
            continue
        mark = float(value)
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100.")
        marks.append(mark)

    if not marks:
        raise ValueError("At least one valid mark is required.")

    return marks


def format_marks(marks: List[float]) -> str:
    """Format marks list for table output."""
    return ", ".join(str(int(mark)) if float(mark).is_integer() else f"{mark:.2f}" for mark in marks)


def print_students_table(students: List[Dict], title: str) -> None:
    """Print students in fixed-width table format."""
    print_border(title)

    if not students:
        print("No student records found.")
        return

    header = f"| {'ID':<4} | {'Name':<24} | {'Marks':<28} | {'Average':<8} | {'Grade':<4} |"
    separator = "-" * len(header)

    print(separator)
    print(header)
    print(separator)

    for student in students:
        marks_text = format_marks(student["marks"])
        if len(marks_text) > 28:
            marks_text = marks_text[:25] + "..."

        row = (
            f"| {student['id']:<4} | "
            f"{student['name']:<24} | "
            f"{marks_text:<28} | "
            f"{student['average']:<8.2f} | "
            f"{student['grade']:<4} |"
        )
        print(row)

    print(separator)


def print_statistics(statistics: Dict) -> None:
    """Display class statistics from single-pass aggregation."""
    print_border("Class Statistics (Single-Pass O(n))")
    print(f"Total Students : {statistics['total_students']}")
    print(f"Class Average  : {statistics['class_average']:.2f}")

    highest = statistics["highest_scorer"]
    lowest = statistics["lowest_scorer"]

    if highest:
        print(
            "Highest Scorer: "
            f"{highest['name']} (ID: {highest['id']}, Avg: {highest['average']:.2f}, Grade: {highest['grade']})"
        )
    else:
        print("Highest Scorer: N/A")

    if lowest:
        print(
            "Lowest Scorer : "
            f"{lowest['name']} (ID: {lowest['id']}, Avg: {lowest['average']:.2f}, Grade: {lowest['grade']})"
        )
    else:
        print("Lowest Scorer : N/A")

    print("\nGrade Breakdown:")
    for grade in GRADE_ORDER:
        print(f"  {grade}: {statistics['grade_breakdown'][grade]}")


def show_menu() -> None:
    """Print numbered menu."""
    print_border("Student Grade Management System - CLI")
    print("1. Add Student")
    print("2. View All Students")
    print("3. View Ranked Students (Bubble Sort)")
    print("4. Search by Name (Linear Search)")
    print("5. Search by Average (Binary Search)")
    print("6. Update Student Marks")
    print("7. Delete Student by ID")
    print("8. Show Class Statistics")
    print("9. Exit")


def run_cli() -> None:
    """Run interactive CLI loop."""
    manager = StudentGradeManager()
    manager.load_demo_data()

    while True:
        show_menu()
        choice = input("\nEnter your choice (1-9): ").strip()

        if choice == "1":
            print_border("Add Student")
            try:
                name = input("Enter student name: ").strip()
                marks_input = input("Enter subject marks (comma-separated): ").strip()
                marks = parse_marks_input(marks_input)

                student = manager.add_student(name, marks)
                print(
                    f"Added: ID={student['id']} | Name={student['name']} | "
                    f"Average={student['average']:.2f} | Grade={student['grade']}"
                )
            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "2":
            students = manager.get_all_students()
            print_students_table(students, "All Students (Array + Hash Map Records)")

        elif choice == "3":
            print_border("Ranked Students (Bubble Sort O(n^2))")
            order_input = input("Choose order: 1=Ascending, 2=Descending: ").strip()
            descending = order_input == "2"
            show_steps_input = input("Show swap steps? (y/n): ").strip().lower()
            show_steps = show_steps_input == "y"

            sorted_students, swap_steps = manager.bubble_sort_students(
                descending=descending,
                show_steps=show_steps,
            )
            order_text = "Descending" if descending else "Ascending"
            print_students_table(sorted_students, f"Ranked by Average ({order_text})")

            if show_steps:
                print_border("Bubble Sort Swap Steps")
                if swap_steps:
                    for step in swap_steps:
                        print(step)
                else:
                    print("No swaps required.")

        elif choice == "4":
            print_border("Search by Name (Linear Search O(n))")
            query = input("Enter full/partial name: ").strip()
            matches = manager.linear_search_by_name(query)
            print_students_table(matches, f"Matches for '{query}'")

        elif choice == "5":
            print_border("Search by Average (Binary Search O(log n) after sorting)")
            try:
                target_average = float(input("Enter exact average to find (e.g., 89.50): ").strip())
                matches = manager.binary_search_by_average(target_average)
                print_students_table(matches, f"Matches for Average = {target_average:.2f}")
            except ValueError:
                print("Invalid average input.")

        elif choice == "6":
            print_border("Update Student Marks")
            try:
                student_id = int(input("Enter student ID: ").strip())
                marks_input = input("Enter NEW marks (comma-separated): ").strip()
                new_marks = parse_marks_input(marks_input)
                updated = manager.update_student_marks(student_id, new_marks)

                if updated:
                    print(
                        f"Updated: ID={updated['id']} | Name={updated['name']} | "
                        f"Average={updated['average']:.2f} | Grade={updated['grade']}"
                    )
                else:
                    print(f"Student with ID {student_id} not found.")
            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "7":
            print_border("Delete Student by ID")
            try:
                student_id = int(input("Enter student ID to delete: ").strip())
                deleted = manager.delete_student_by_id(student_id)
                if deleted:
                    print(f"Deleted student with ID {student_id}.")
                else:
                    print(f"Student with ID {student_id} not found.")
            except ValueError:
                print("Invalid ID input.")

        elif choice == "8":
            statistics = manager.get_statistics()
            print_statistics(statistics)

        elif choice == "9":
            print_border("Exiting")
            print("Thank you. Goodbye.")
            break

        else:
            print("Invalid menu choice. Please select from 1-9.")


if __name__ == "__main__":
    run_cli()
