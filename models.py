"""Student data model for the Student Record Management CLI."""

from __future__ import annotations


class Student:
    """Represent one student's record."""

    student_id: str
    name: str
    course: str
    semester: int
    marks: float

    # Initialize a student with the values supplied by the caller.
    def __init__(
        self,
        student_id: str,
        name: str,
        course: str,
        semester: int,
        marks: float,
    ) -> None:
        """Store the student's five record fields."""
        self.student_id = student_id
        self.name = name
        self.course = course
        self.semester = semester
        self.marks = marks

    # Convert the student to a dictionary for storage or serialization.
    def to_dict(self) -> dict:
        """Return the student's fields as a dictionary."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "course": self.course,
            "semester": self.semester,
            "marks": self.marks,
        }

    # Rebuild a student from dictionary data loaded from storage.
    @classmethod
    def from_dict(cls, data: dict) -> Student:
        """Create a student from a dictionary of record fields."""
        return cls(
            student_id=data["student_id"],
            name=data["name"],
            course=data["course"],
            semester=int(data["semester"]),
            marks=float(data["marks"]),
        )

    # Provide a concise summary for display to users.
    def __str__(self) -> str:
        """Return a readable one-line summary of the student."""
        return (
            f"{self.student_id}: {self.name} | {self.course} | "
            f"Semester {self.semester} | Marks: {self.marks}"
        )

    # Show constructor-style details to help with debugging.
    def __repr__(self) -> str:
        """Return an unambiguous representation of the student."""
        return (
            f"Student(student_id={self.student_id!r}, name={self.name!r}, "
            f"course={self.course!r}, semester={self.semester!r}, "
            f"marks={self.marks!r})"
        )

    # Compare students by their unique student IDs.
    def __eq__(self, other: object) -> bool:
        """Return whether another student has the same ID."""
        if not isinstance(other, Student):
            return NotImplemented
        return self.student_id == other.student_id

    # Make students usable as dictionary keys and set members.
    def __hash__(self) -> int:
        """Return a hash derived from the student's ID."""
        return hash(self.student_id)