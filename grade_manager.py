students = []


def get_grade(mark):
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def add_student():
    while True:
        name = input("Enter student name: ").strip()
        if name:
            break
        print("Name cannot be empty.")

    while True:
        value = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            mark = int(value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if 0 <= mark <= 100:
            break
        print("Mark must be between 0 and 100.")

    students.append({"name": name, "mark": mark, "grade": get_grade(mark)})
    print(f"Added {name} with mark {mark}.")


def show_results():
    if not students:
        print("\nNo students added yet.")
        return

    name_width = max(len("Name"), max(len(student["name"]) for student in students))
    print()
    print(f"{'Name':<{name_width}}  {'Mark':>4}  {'Grade':>5}")
    for student in students:
        print(
            f"{student['name']:<{name_width}}  "
            f"{student['mark']:>4}  "
            f"{student['grade']:>5}"
        )

    marks = [student["mark"] for student in students]
    average = sum(marks) / len(marks)
    print(
        f"Average: {average:.1f}"
        f"  Highest: {max(marks)}"
        f"  Lowest: {min(marks)}"
    )


def main():
    print("Student Grade Manager")
    while True:
        print("\nMenu")
        print("1. add")
        print("2. show")
        print("3. quit")

        try:
            choice = input("Choose an option (add, show, quit): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if choice in ("1", "add"):
            add_student()
        elif choice in ("2", "show"):
            show_results()
        elif choice in ("3", "quit"):
            print("Goodbye!")
            break
        else:
            print("Invalid option. Enter add, show, or quit.")


if __name__ == "__main__":
    main()
