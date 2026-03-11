"""Core data and algorithm layer for the Student Grade Management System.

This module intentionally implements core DSA operations manually:
- Array + Hash Map: list of dictionaries for records
- Bubble Sort: manual O(n^2) sorting
- Linear Search: O(n) name search
- Binary Search: O(log n) search over sorted averages
- Single-pass statistics: O(n)
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple


GRADE_ORDER = ["A+", "A", "B", "C", "D", "F"]


class StudentGradeManager:
    """Manage student records with explicit DSA-focused implementations.

    Data structure:
    - self.students is a LIST of DICTIONARIES.
    - The list behaves like a dynamic array (ordered storage).
    - Each dictionary gives O(1) average-case key access (hash map behavior).
    """

    def __init__(self) -> None:
        self.students: List[Dict] = []
        self.next_student_id: int = 1

    def _calculate_average(self, marks: List[float]) -> float:
        """Compute average marks.

        DSA note: Single pass over marks list.
        Time Complexity: O(m), where m = number of subjects.
        Space Complexity: O(1).
        """
        if not marks:
            return 0.0

        total = 0.0
        for mark in marks:
            total += mark
        return round(total / len(marks), 2)

    def _calculate_grade(self, average: float) -> str:
        """Map numeric average to a grade bucket.

        DSA note: Constant-time conditional checks.
        Time Complexity: O(1)
        Space Complexity: O(1)
        """
        if 90 <= average <= 100:
            return "A+"
        if 80 <= average < 90:
            return "A"
        if 70 <= average < 80:
            return "B"
        if 60 <= average < 70:
            return "C"
        if 50 <= average < 60:
            return "D"
        return "F"

    def add_student(self, name: str, marks: List[float]) -> Dict:
        """Add a new student with auto-increment ID.

        DSA note: Append to dynamic array list (amortized O(1)).
        Time Complexity: O(m), where m = number of subject marks.
        Space Complexity: O(1) extra (excluding the new student record storage).
        """
        average = self._calculate_average(marks)
        student = {
            "id": self.next_student_id,
            "name": name.strip(),
            "marks": marks,
            "average": average,
            "grade": self._calculate_grade(average),
        }
        self.students.append(student)
        self.next_student_id += 1
        return student

    def get_all_students(self) -> List[Dict]:
        """Return all students.

        DSA note: Returns a shallow copy of list for safe read operations.
        Time Complexity: O(n)
        Space Complexity: O(n) for copied list references.
        """
        return self.students.copy()

    def bubble_sort_students(
        self,
        descending: bool = False,
        show_steps: bool = False,
    ) -> Tuple[List[Dict], List[str]]:
        """Sort students by average using manual Bubble Sort.

        DSA concept:
        - Bubble Sort repeatedly compares adjacent elements and swaps them.
        - Largest/smallest values "bubble" to the end/start each pass.

        Time Complexity: O(n^2)
        Space Complexity: O(1) auxiliary for in-place swaps on working list,
                         O(n) only because we first copy source list for non-destructive behavior.
        """
        sorted_students = [student.copy() for student in self.students]
        swap_steps: List[str] = []
        n = len(sorted_students)

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                left_avg = sorted_students[j]["average"]
                right_avg = sorted_students[j + 1]["average"]

                should_swap = left_avg > right_avg
                if descending:
                    should_swap = left_avg < right_avg

                if should_swap:
                    if show_steps:
                        swap_steps.append(
                            "Pass {pass_no}, swap index {left_idx} ({left_name}:{left_avg}) "
                            "with index {right_idx} ({right_name}:{right_avg})".format(
                                pass_no=i + 1,
                                left_idx=j,
                                left_name=sorted_students[j]["name"],
                                left_avg=left_avg,
                                right_idx=j + 1,
                                right_name=sorted_students[j + 1]["name"],
                                right_avg=right_avg,
                            )
                        )
                    sorted_students[j], sorted_students[j + 1] = (
                        sorted_students[j + 1],
                        sorted_students[j],
                    )
                    swapped = True

            if not swapped:
                if show_steps:
                    swap_steps.append(f"Pass {i + 1}: no swaps, array is sorted.")
                break

        return sorted_students, swap_steps

    def linear_search_by_name(self, query: str) -> List[Dict]:
        """Find students where name contains the query (case-insensitive).

        DSA concept: Linear Search scans each element one-by-one.
        Time Complexity: O(n)
        Space Complexity: O(k), where k = number of matched results.
        """
        normalized_query = query.strip().lower()
        matches: List[Dict] = []

        for student in self.students:
            if normalized_query in student["name"].lower():
                matches.append(student)

        return matches

    def binary_search_by_average(self, target_average: float) -> List[Dict]:
        """Find students by average using manual Binary Search.

        DSA concept:
        - Binary Search requires sorted data.
        - We first bubble-sort by average ascending, then divide search range by half.

        Time Complexity: O(n^2) + O(log n) due to required Bubble Sort preparation.
        Space Complexity: O(n) for sorted working list copy.
        """
        sorted_students, _ = self.bubble_sort_students(descending=False, show_steps=False)

        left = 0
        right = len(sorted_students) - 1
        matched_index = -1

        while left <= right:
            mid = (left + right) // 2
            mid_average = sorted_students[mid]["average"]

            if mid_average == target_average:
                matched_index = mid
                break
            if mid_average < target_average:
                left = mid + 1
            else:
                right = mid - 1

        if matched_index == -1:
            return []

        # Expand both sides to collect all students with same average.
        matches = [sorted_students[matched_index]]

        scan_left = matched_index - 1
        while scan_left >= 0 and sorted_students[scan_left]["average"] == target_average:
            matches.append(sorted_students[scan_left])
            scan_left -= 1

        scan_right = matched_index + 1
        while (
            scan_right < len(sorted_students)
            and sorted_students[scan_right]["average"] == target_average
        ):
            matches.append(sorted_students[scan_right])
            scan_right += 1

        return matches

    def update_student_marks(self, student_id: int, new_marks: List[float]) -> Optional[Dict]:
        """Update marks for student ID and recompute average + grade.

        DSA concept: Linear scan to locate record in an unsorted list.
        Time Complexity: O(n + m), where m = number of new marks.
        Space Complexity: O(1)
        """
        for student in self.students:
            if student["id"] == student_id:
                student["marks"] = new_marks
                student["average"] = self._calculate_average(new_marks)
                student["grade"] = self._calculate_grade(student["average"])
                return student
        return None

    def delete_student_by_id(self, student_id: int) -> bool:
        """Delete student by ID.

        DSA concept:
        - Linear search to find index.
        - Deletion from middle of array-backed list shifts elements.

        Time Complexity: O(n)
        Space Complexity: O(1)
        """
        for index, student in enumerate(self.students):
            if student["id"] == student_id:
                del self.students[index]
                return True
        return False

    def get_statistics(self) -> Dict:
        """Compute class statistics in a single pass.

        DSA concept:
        - Single traversal with running aggregates.
        - Grade breakdown uses dictionary counters (hash map).

        Time Complexity: O(n)
        Space Complexity: O(1), fixed-size grade buckets.
        """
        total_students = len(self.students)
        grade_breakdown = {grade: 0 for grade in GRADE_ORDER}

        if total_students == 0:
            return {
                "total_students": 0,
                "class_average": 0.0,
                "highest_scorer": None,
                "lowest_scorer": None,
                "grade_breakdown": grade_breakdown,
            }

        running_total_average = 0.0
        highest_scorer = self.students[0]
        lowest_scorer = self.students[0]

        for student in self.students:
            running_total_average += student["average"]

            if student["average"] > highest_scorer["average"]:
                highest_scorer = student
            if student["average"] < lowest_scorer["average"]:
                lowest_scorer = student

            grade_breakdown[student["grade"]] += 1

        class_average = round(running_total_average / total_students, 2)

        return {
            "total_students": total_students,
            "class_average": class_average,
            "highest_scorer": highest_scorer,
            "lowest_scorer": lowest_scorer,
            "grade_breakdown": grade_breakdown,
        }

    def load_demo_data(self) -> None:
        """Load startup demo records.

        Time Complexity: O(d * m), d = demo students, m = marks/student.
        Space Complexity: O(d)
        """
        demo_students = [
            ("Aarav Sharma", [88, 92, 79, 85]),
            ("Meera Iyer", [95, 91, 97, 93]),
            ("Rohan Verma", [67, 72, 70, 69]),
            ("Ananya Gupta", [54, 58, 51, 56]),
            ("Kabir Khan", [42, 48, 44, 46]),
            ("Isha Nair", [76, 81, 73, 78]),
        ]

        for name, marks in demo_students:
            self.add_student(name, marks)
