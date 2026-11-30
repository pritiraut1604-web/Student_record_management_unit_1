# Algorithms and Pseudocode

## Add student
1. Read roll number; reject blank or duplicate.
2. Read name and department.
3. Read semester; validate 1–8.
4. Read comma-separated subject marks; require at least one mark, each 0–100.
5. Read attendance; validate 0–100.
6. Create record, append to list, save data, show success.

```text
FUNCTION AddStudent
  READ roll
  IF roll blank OR roll already exists: DISPLAY error; RETURN
  READ name, department, semester, marks, attendance
  IF fields invalid: DISPLAY error; RETURN
  APPEND student record
  SAVE records
  DISPLAY success
END FUNCTION
```

## Search
```text
READ roll number
FIND record matching roll (case-insensitive)
IF found: DISPLAY record and marks
ELSE: DISPLAY not found
```

## Average and grade
```text
average = sum(marks) / count(marks)
IF average >= 90: grade A
ELSE IF >= 80: B
ELSE IF >= 70: C
ELSE IF >= 60: D
ELSE IF >= 50: E
ELSE: F
```

## Display records
If list is empty, display a message; otherwise print each record with calculated average and grade.

## Main menu
Repeat displaying menu and reading choice. Dispatch options 1–4 to operations, 5 exits, any other choice displays validation message.
