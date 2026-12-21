# Task 3: Marks Grader Application
# Name: Idris Ahmed

def calculate_grade(average):
    """Function to return grade based on average"""
    if average >= 80:
        return "A - Excellent"
    elif average >= 60:
        return "B - Good"
    elif average >= 50:
        return "C - Pass"
    else:
        return "D - Needs Improvement"

# Get student name
name = input("Enter student name: ")

# Use a list to store the 3 marks
marks = []
subjects = ["Subject 1", "Subject 2", "Subject 3"]

# Loop through 3 subjects
for subject in subjects:
    while True:  # while loop keeps asking until valid mark
        mark = float(input(f"Enter mark for {subject} (0-100): "))
        if 0 <= mark <= 100:
            marks.append(mark)
            break
        else:
            print("Invalid mark! Please enter a mark between 0 and 100.")

# Calculate total and average
total = sum(marks)
average = total / len(marks)
grade = calculate_grade(average)

# Display formatted summary
print("------------------------------")
print(f"Student Name: {name}")
print(f"Marks: {marks}")
print(f"Total: {total}")
print(f"Average: {average:.2f}")
print(f"Grade: {grade}")
print("------------------------------")
