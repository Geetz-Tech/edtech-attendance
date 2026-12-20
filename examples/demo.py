"""Demo: one week of attendance for two classes."""
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from attendance import AttendanceRegister

register = AttendanceRegister()
students = [("S101", "Anitha", "10-A"), ("S102", "Rahul", "10-A"),
            ("S103", "Meera", "10-B"), ("S104", "Kavin", "10-B")]
for sid, name, cls in students:
    register.add_student(sid, name, cls)

week = {
    "S101": ["present"] * 5,
    "S102": ["present", "absent", "late", "absent", "present"],
    "S103": ["present", "present", "present", "late", "present"],
    "S104": ["absent", "absent", "present", "absent", "late"],
}
for sid, statuses in week.items():
    for i, status in enumerate(statuses, start=1):
        register.mark(sid, status, date(2026, 12, i))

for cls in ("10-A", "10-B"):
    print(f"{cls} attendance: {register.class_percentage(cls)}%")
print("\nNeeds a parent call (below 75%):")
for student in register.low_attendance():
    print(f"  {student['name']} ({student['class']}): {student['percentage']}%")
