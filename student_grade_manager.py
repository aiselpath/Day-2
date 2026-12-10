def get_student_count():
    while True:
        try:
            student_count = int(input("How many students do you want to enter? "))
            if student_count < 1:
                print("Please enter a number greater than 0.")
                continue
            return student_count
        except Exception as e:
            print(f"Invalid input: {e}. Please enter a whole number.")


def get_mark(student_name):
    while True:
        try:
            mark = int(input(f"Enter marks for {student_name} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except Exception as e:
            print(f"Invalid input: {e}. Please enter a whole number.")


def calculate_grade(mark):
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "F"


def main():
    students = []
    student_count = get_student_count()

    for student_number in range(1, student_count + 1):
        print(f"\nStudent {student_number}")
        name = input("Enter the student's name: ")
        mark = get_mark(name)
        students.append((name, mark, calculate_grade(mark)))

    print("\nStudent marks and grades")
    for name, mark, grade in students:
        print(f"{name}: {mark} - Grade {grade}")


if __name__ == "__main__":
    main()
