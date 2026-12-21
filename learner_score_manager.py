# Task 2: Learner Score Manager
# Name: Idris Ahmed

def get_result(score):
    """Returns Pass if score is 50 or above, else Needs improvement"""
    if score >= 50:
        return "Pass"
    else:
        return "Needs improvement"

# Lists to store names and scores
names = []
scores = []

# Collect 3 learners - use loop
for i in range(3):
    name = input(f"Enter name of learner {i + 1}: ")
    names.append(name)

    # Validation: score must be 0-100, ask again if not
    while True:
        score = float(input(f"Enter score for {name} (0-100): "))
        if 0 <= score <= 100:
            scores.append(score)
            break
        else:
            print("Invalid score! Please enter a score between 0 and 100.")

# Display each learner's name, score and result - use loop
print("\nLearner | Score | Result")
print("-------------------------")
for i in range(3):
    result = get_result(scores[i])
    print(f"{names[i]} | {scores[i]} | {result}")

# Calculate and display class average
average = sum(scores) / len(scores)
print(f"\nClass average: {average:.1f}")

# Decision statement for class average
if average >= 50:
    print("Class average result: Pass")
else:
    print("Class average result: Needs improvement")
