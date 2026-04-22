def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent performance! Keep it up 🌟"
    elif marks >= 80:
        return "B", "Very good job! Stay consistent 👍"
    elif marks >= 70:
        return "C", "Good work! Keep improving 💪"
    elif marks >= 60:
        return "D", "You passed! Practice more 📘"
    else:
        return "F", "Don't give up. Work harder next time 🚀"

while True:
    student_name = input("Enter student name: ")

    try:
        marks = float(input("Enter student marks (0 to 100): "))

        if 0 <= marks <= 100:
            grade, message = calculate_grade(marks)

            print("\n📋 Result")
            print("Student Name :", student_name)
            print("Marks        :", marks)
            print("Grade        :", grade)
            print("Message      :", message)
            break
        else:
            print("❌ Marks must be between 0 and 100. Try again.\n")

    except ValueError:
        print("❌ Invalid input. Please enter numeric marks.\n")