# Flowchart Logic (text form)

## Main menu
```text
[Start] -> [Load saved records] -> [Display menu / Read choice]
  -> <Choice 1?> Yes -> [Add student] -> back to menu
  -> <Choice 2?> Yes -> [Display records] -> back to menu
  -> <Choice 3?> Yes -> [Search roll] -> back to menu
  -> <Choice 4?> Yes -> [Calculate average & grade] -> back to menu
  -> <Choice 5?> Yes -> [Goodbye] -> [End]
  -> [Invalid choice] -> back to menu
```

## Add student
```text
[Start] -> [Input fields] -> <Roll unique and valid?>
  No -> [Show validation error] -> [End]
  Yes -> [Append record and save] -> [Success message] -> [End]
```

## Search
```text
[Start] -> [Input roll] -> <Record found?>
  Yes -> [Display record] -> [End]
  No -> [Not-found message] -> [End]
```

## Average and grade
```text
[Start] -> [Find record] -> <Found?>
  No -> [Not-found message] -> [End]
  Yes -> [Average marks] -> [Select grade from scale] -> [Display] -> [End]
```
