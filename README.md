# Coding and Build Practical Assessment

**Name:** Idris Ahmed

This repository contains my work for the Coding and Build Practical Examination. It includes a beginner Python program and demonstrates version control using GitHub.


## Task 2: Learner Score Manager
- File: learner_score_manager.py
- Collects 3 learner names and scores using input() and float().
- Stores names and scores in Python lists.
- Uses function get_result(score) with return to give Pass / Needs improvement.
- Uses loop to process and display all learners.
- Calculates class average and displays Pass if average >= 50 else Needs improvement.
- Validates scores 0-100, asks to re-enter if invalid.

## Task 3: Marks Grader Application
- File: marks_grader.py
- Asks for student name and three subject marks using input().
- Stores marks in a list.
- Uses a while loop to keep asking until mark is valid (0-100).
- Uses a for loop to collect the 3 marks.
- Calculates total with sum() and average with total / 3.
- Uses a function calculate_grade() with if/elif/else to assign grade: 80+ = A, 60+ = B, 50+ = C, below 50 = D.
- Displays formatted summary with name, marks, total, average, and grade.


## Task 4: Final Review and Testing
- Tested hello.py - prints greeting correctly.
- Tested calculator.py - tested with 10 and 5, and with 0 for division check. All operations work.
- Tested marks_grader.py - tested with valid marks (80, 70, 60) and invalid marks (-5, 120). Invalid marks ask again correctly.
- All programs run without errors.

## How to Run
1. Download or clone this repository.
2. Run any file with: python hello.py / python calculator.py / python marks_grader.py
3. Follow the on-screen prompts to enter input.

## What I Learned
## Task 4: Vibe Coding - Task Reminder Application
- File: task_reminder.py
- AI Tool Used: Meta AI
- Original Prompt: "Create a beginner-friendly Python program for a Task Reminder App. It should ask the user to enter at least three tasks, store them in a list, and display them in a numbered list. Use comments and explain the main parts."
- The program uses a list to store tasks and a while loop to keep asking until user types 'done', and a for loop to display numbered tasks.
- Code Review: I checked the AI code. It used a list correctly and a loop correctly. I understood that tasks.append() adds to the list and the for loop prints with numbering.
- Improvement Made: The original AI code allowed empty tasks if user just pressed Enter. I added a check: if task.strip() == "" then show "Task cannot be empty!" and ask again. I also added a check to ensure at least 3 tasks before allowing 'done'.
- Test 1: Input: Buy books, Do homework, Clean room, done -> Output: 1. Buy books 2. Do homework 3. Clean room, Total tasks: 3 - PASSED
- Test 2: Input: (press Enter empty), Study, Play, Read, done -> Output: "Task cannot be empty!" then list shows 3 tasks - PASSED
- How to use variables, data types, input() and print().
- How to use if/elif/else, for loops, and while loops.
- How to use lists and functions.
- How to use GitHub for version control with meaningful commit messages.
- ## Task 2: Learner Score Manager
- File: learner_score_manager.py
- Collects 3 learner names and scores using input() and float().
- Stores names and scores in Python lists.
- ## Task 3: Debugging and Correction
- File: debugging_task.py
- Error 1: Inputs were strings, fixed by using int(input()) for both numbers.
- Error 2: Used = instead of == in if condition, fixed to if total % 2 == 0:
- Error 3: Indentation error on print under else:, fixed by indenting correctly.
- Test: Input 5 and 3 -> total 8 -> "The total is even" - PASS
- Uses function get_result(score) with return to give Pass / Needs improvement.
- Uses loop to process and display all learners.
- Calculates class average and displays Pass if average >= 50 else Needs improvement.
- Validates scores 0-100, asks to re-enter if invalid.
