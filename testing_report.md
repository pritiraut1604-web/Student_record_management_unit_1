# Testing Report

| Test | Input/action | Expected result |
|---|---|---|
| Add valid record | Unique roll, valid fields/marks | Record added and saved |
| Duplicate roll | Reuse existing roll | Rejected |
| Empty roll | Blank roll | Validation error |
| Invalid semester | 0 or 9 | Validation error |
| Marks out of range | Negative or >100 | Validation error |
| Invalid attendance | Outside 0–100 | Validation error |
| Display empty list | No records | Empty-state message |
| Search existing | Valid roll | Record details shown |
| Search unknown | Unknown roll | Not-found message |
| Grade boundary | 90, 80, 70, etc. | Correct grade for defined scale |
| Invalid menu | Choice outside 1–5 | Message; menu continues |
| Exit | Choice 5 | Program terminates cleanly |

Automated tests are provided in `tests/test_student_management.py`. Run them with `python -m unittest discover -s tests -v`.
