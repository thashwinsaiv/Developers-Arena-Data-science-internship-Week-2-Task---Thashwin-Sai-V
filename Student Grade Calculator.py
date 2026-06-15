# Student Grade Calculator

def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent Work! Keep shining! "
    elif marks >= 80:
        return "B", "Very Good! Keep it up! "
    elif marks >= 70:
        return "C", "Good Job! You can do even better! "
    elif marks >= 60:
        return "D", "Keep Working Hard! You are improving! "
    else:
        return "F", "Don't give up! Practice makes perfect! "


# Get student name
student_name = input("Enter student name: ")

# Validate marks input
while True:
    try:
        marks = int(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print(" Invalid input! Please enter marks between 0 and 100.")

    except ValueError:
        print("Invalid input! Please enter a numeric value.")


# Calculate grade and message
grade, message = calculate_grade(marks)

# Display result
print("RESULT FOR", student_name.upper() + ":")
print("Marks:", str(marks) + "/100")
print("Grade:", grade)
print("Message:", message)