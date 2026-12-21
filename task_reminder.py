# Task 4: Vibe Coding - Task Reminder Application
# AI Tool Used: Meta AI
# Name: Idris Ahmed

# List to store tasks
tasks = []

print("=== Task Reminder App ===")
print("Enter at least 3 tasks. Type 'done' when finished.")

# Loop to collect tasks from user
while True:
    task = input("Enter a task (or type 'done' to finish): ")

    # Improvement: Do not allow empty tasks
    if task.strip() == "":
        print("Task cannot be empty! Please enter a task.")
        continue

    if task.lower() == "done":
        # Check that user entered at least 3 tasks
        if len(tasks) < 3:
            print(f"You need at least 3 tasks. You have only {len(tasks)}. Keep adding.")
            continue
        break

    tasks.append(task)
    print(f"Added: {task}")

# Display tasks in a numbered list
print("\n--- Your Task List ---")
for i in range(len(tasks)):
    print(f"{i + 1}. {tasks[i]}")

print(f"\nTotal tasks: {len(tasks)}")
print("Good luck completing your tasks!")
