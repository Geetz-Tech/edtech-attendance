"""School attendance tracker.

Attendance looks simple until a parent asks, "why is my child's
percentage 71%?" Then the school needs clean records: who was present,
absent or late, class-wise percentages, and an early warning list
before low attendance becomes a bigger problem.
"""
from collections import defaultdict
from datetime import date

VALID_STATUSES = ("present", "absent", "late")


class AttendanceRegister:
    def __init__(self):
        self.students = {}                       # student_id -> (name, class)
        self.records = defaultdict(dict)         # student_id -> {day: status}

    def add_student(self, student_id, name, class_name):
        if student_id in self.students:
            raise ValueError(f"student already exists: {student_id}")
        self.students[student_id] = (name, class_name)

    def mark(self, student_id, status, day=None):
        if student_id not in self.students:
            raise KeyError(f"unknown student: {student_id}")
        status = status.lower()
        if status not in VALID_STATUSES:
            raise ValueError(f"status must be one of {VALID_STATUSES}")
        # Marking the same day again corrects the record instead of
        # creating a duplicate. Teachers do make mistakes at 8 AM.
        self.records[student_id][day or date.today()] = status

    def percentage(self, student_id, month=None):
        """Attendance % for a student. Late counts as attended."""
        days = self.records.get(student_id, {})
        if month:  # (year, month)
            days = {d: s for d, s in days.items()
                    if (d.year, d.month) == month}
        if not days:
            return 100.0
        attended = sum(1 for s in days.values() if s in ("present", "late"))
        return round(attended / len(days) * 100, 1)

    def class_percentage(self, class_name, month=None):
        ids = [sid for sid, (_, cls) in self.students.items()
               if cls == class_name]
        if not ids:
            return 100.0
        return round(sum(self.percentage(sid, month) for sid in ids)
                     / len(ids), 1)

    def low_attendance(self, threshold=75.0, month=None):
        """Students below the threshold, worst first. Call parents early."""
        result = []
        for sid, (name, class_name) in self.students.items():
            pct = self.percentage(sid, month)
            if pct < threshold:
                result.append({"student_id": sid, "name": name,
                               "class": class_name, "percentage": pct})
        return sorted(result, key=lambda r: r["percentage"])

    def monthly_report(self, year, month):
        classes = sorted({cls for _, cls in self.students.values()})
        return {
            "month": f"{year}-{month:02d}",
            "classes": {cls: self.class_percentage(cls, (year, month))
                        for cls in classes},
            "low_attendance": self.low_attendance(month=(year, month)),
            "students": len(self.students),
        }


if __name__ == "__main__":
    register = AttendanceRegister()
    register.add_student("S101", "Anitha", "10-A")
    register.add_student("S102", "Rahul", "10-A")
    register.add_student("S103", "Meera", "10-B")
    for day in range(1, 6):
        d = date(2026, 12, day)
        register.mark("S101", "present", d)
        register.mark("S102", "absent" if day in (2, 4) else "late", d)
        register.mark("S103", "present", d)
    print("10-A attendance:", register.class_percentage("10-A"), "%")
    print("Low attendance:", register.low_attendance())
    print("December report:", register.monthly_report(2026, 12))
