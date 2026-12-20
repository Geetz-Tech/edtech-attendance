# EdTech Attendance

**Attendance is easy. Answering "why 71%?" is the hard part.**

A small Python attendance register for schools: present / absent / late, class-wise percentages, a low-attendance warning list for early parent calls, and a monthly report. Built from the school-management problems I work on.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Tests](https://img.shields.io/badge/tests-7%20passing-brightgreen)](#tests)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## The problem

Every school marks attendance. The trouble starts later: a parent questions a percentage, a class teacher needs to know who to call this week, and the office needs a monthly number they can defend.

| Need | What usually goes wrong |
|---|---|
| Student percentage | Late marked as absent, percentage looks unfair |
| Corrections | Teacher fixes a mistake, now there are two records |
| Early warning | Low attendance noticed at term-end, too late to help |
| Class report | Percentages averaged by hand, differently every month |

## Features

| Feature | Detail |
|---|---|
| Present / absent / late | Late counts as attended, but stays visible as late |
| Safe corrections | Re-marking a day overwrites, never duplicates |
| Class-wise percentage | One call per class, optional month filter |
| Low-attendance list | Below threshold, worst first — the order calls get made |
| Monthly report | Class percentages + warning list in one dict |
| Zero dependencies | Pure Python standard library |

## Quick start

```python
from datetime import date
from attendance import AttendanceRegister

register = AttendanceRegister()
register.add_student("S101", "Anitha", "10-A")
register.mark("S101", "present", date(2026, 12, 1))
register.mark("S101", "late", date(2026, 12, 2))

print(register.percentage("S101"))        # 100.0 - late still attended
print(register.class_percentage("10-A"))  # 100.0
print(register.low_attendance())          # [] - nobody to call
```

Run the demo:

```bash
python3 examples/demo.py
```

```
10-A attendance: 80.0%
10-B attendance: 70.0%

Needs a parent call (below 75%):
  Kavin (10-B): 40.0%
  Rahul (10-A): 60.0%
```

## Design decisions

- **Late ≠ absent.** The percentage counts late as attended; the record still says late, so patterns stay visible.
- **Corrections overwrite.** Real registers get fixed at 8 AM — the system should absorb that, not duplicate it.
- **Worst-first warning list**, because that is the order a class teacher actually makes the calls.

More thinking in [notes.md](notes.md).

## Project structure

```
edtech-attendance/
├── attendance.py        # register, percentages, reports
├── test_attendance.py   # unit tests
├── examples/
│   └── demo.py          # runnable example
├── notes.md             # design notes
└── README.md
```

## Tests

```bash
python3 -m unittest -v
```

7 tests: percentages, late handling, corrections, class averages, warning list, monthly report, invalid input.

## Roadmap

- [ ] Approved leave that does not hurt the percentage
- [ ] CSV export teachers can open in Excel
- [ ] Parent notification list with contact-ready format
- [ ] FastAPI version for a school office dashboard

## About

I build ERP, education-tech and AI workflow systems for businesses in India and the GCC. This repo is a small, clean slice of that world — one real problem, solved properly.

**Geetha K S** · Founder @ Kripra's Digital AI · CTO @ Krishvi International
[GitHub](https://github.com/Geetz-Tech) · [Kripra's Digital AI](https://kriprasdigitalai.com)

## License

MIT — see [LICENSE](LICENSE).
