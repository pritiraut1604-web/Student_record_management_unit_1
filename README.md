# Student Record and Academic Management System

A beginner-friendly, menu-driven Python console prototype for managing basic student academic records. Built to meet the Unit 1 computational-thinking and basic-programming assignment requirements.

## Features
- Add student details (roll number, name, department, semester, marks, attendance)
- Reject duplicate roll numbers
- Display student records
- Search by roll number
- Calculate average marks and grade
- Save records locally in `students.json`
- Validate user input and handle invalid menu selections

## Requirements
- Python 3.8 or newer
- No third-party packages

## Run
```bash
python student_management.py
```
Records are saved in `students.json` beside the Python program when students are added.

## Grade scale used (prototype assumption)
| Average | Grade |
|---:|:---:|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| 50–59.99 | E |
| Below 50 | F |

Confirm/replace this grading scale with your institution's official policy if applicable.

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
Student_Record_Academic_Management_System/
├── student_management.py
├── students.json             # generated locally; ignored by Git
├── README.md
├── .gitignore
├── docs/
│   ├── problem_statement.md
│   ├── requirements.md
│   ├── algorithms_pseudocode.md
│   ├── flowcharts.md
│   ├── testing_report.md
│   └── reflection_template.md
└── tests/
    └── test_student_management.py
```

## GitHub upload
```bash
git init
git add .
git commit -m "Initial commit: Student Academic Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Create an empty repository on GitHub first, then replace the remote URL above with your repository URL. Do not upload private student data.
