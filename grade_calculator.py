def calculate_grade(marks):
    if 90 <= marks <= 100:
        return "A", "Excellent work! 🌟"
    elif 80 <= marks <= 89:
        return "B", "Very Good! Keep it up! 👍"
    elif 70 <= marks <= 79:
        return "C", "Good job! 😊"
    elif 60 <= marks <= 69:
        return "D", "You passed, but improve! 📘"
    elif 0 <= marks < 60:
        return "F", "Failed. Try again! ❌"
    else:
        return None, "Invalid marks entered!"


def main():
    name = input("Enter student name: ")
    
    try:
        marks = int(input("Enter marks (0-100): "))
    except ValueError:
        print("❌ Please enter valid numeric marks!")
        return

    grade, message = calculate_grade(marks)

    if grade is None:
        print(message)
        return

    print("\n📊 RESULT FOR {}:".format(name.upper()))
    print(f"Marks: {marks}/100")
    print(f"Grade: {grade}")
    print(f"Message: {message}")


if __name__ == "__main__":
    main()