import unittest
from datetime import date

from attendance import AttendanceRegister


class TestAttendance(unittest.TestCase):
    def setUp(self):
        self.register = AttendanceRegister()
        self.register.add_student("S101", "Anitha", "10-A")
        self.register.add_student("S102", "Rahul", "10-A")
        for day in range(1, 6):
            d = date(2026, 12, day)
            self.register.mark("S101", "present", d)
            self.register.mark("S102", "absent" if day in (2, 4) else "present", d)

    def test_percentage(self):
        self.assertEqual(self.register.percentage("S101"), 100.0)
        self.assertEqual(self.register.percentage("S102"), 60.0)

    def test_late_counts_as_attended(self):
        self.register.mark("S102", "late", date(2026, 12, 2))
        self.assertEqual(self.register.percentage("S102"), 80.0)

    def test_remarking_same_day_corrects_record(self):
        self.register.mark("S101", "absent", date(2026, 12, 1))
        self.assertEqual(self.register.percentage("S101"), 80.0)

    def test_class_percentage(self):
        self.assertEqual(self.register.class_percentage("10-A"), 80.0)

    def test_low_attendance_warning_list(self):
        low = self.register.low_attendance(threshold=75)
        self.assertEqual([s["student_id"] for s in low], ["S102"])

    def test_invalid_status_and_unknown_student(self):
        with self.assertRaises(ValueError):
            self.register.mark("S101", "holiday")
        with self.assertRaises(KeyError):
            self.register.mark("S999", "present")

    def test_monthly_report(self):
        report = self.register.monthly_report(2026, 12)
        self.assertEqual(report["month"], "2026-12")
        self.assertEqual(report["classes"]["10-A"], 80.0)
        self.assertEqual(report["students"], 2)


if __name__ == "__main__":
    unittest.main()
