# Task 3: Debugging and Correction
# Name: Idris Ahmed

# ERROR 1 FIXED: Convert inputs to int() before adding
# Original code added strings like "5" + "3" = "53"
first_number = int(input("Enter first number: "))
second_number = int(input("Enter second number: "))

total = first_number + second_number

# ERROR 2 FIXED: Use == not = for comparison
# = is for giving value, == is for checking if equal
if total % 2 == 0:
    print("The total is even")
else:
    # ERROR 3 FIXED: Indentation - this line must be indented under else:
    print("The total is odd")
