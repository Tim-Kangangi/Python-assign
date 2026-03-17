def student_grade_manager(students):
    print("\n" + "=" * 50)
    print("STUDENT GRADE MANAGER")
    print("=" * 50)

    print("\nStudent Records:")
    print("-" * 30)
    for name, score in students.items():
        print(f"{name:<10} : {score} marks")

    total_students = len(students)
    total_scores = sum(students.values())
    average_score = total_scores / total_students

    top_student = max(students, key=students.get)
    highest_score = students[top_student]

    uppercase_students = {name.upper(): score for name, score in students.items()}

    print("\nClass Statistics:")
    print("-" * 30)
    print(f"Average Score : {average_score:.2f}")
    print(f"Top Student   : {top_student.upper()} ({highest_score} marks)")

    print("\nUppercase Names:")
    print("-" * 30)
    for name, score in uppercase_students.items():
        print(f"{name:<10} : {score} marks")

    print("\nSummary:")
    print("-" * 30)
    print(f"Total Students : {total_students}")
    print(f"Total Marks    : {total_scores}")
    print(f"Highest Mark   : {highest_score}")
    print(f"Lowest Mark    : {min(students.values())}")

    print("\n" + "=" * 50)
    print("REPORT COMPLETE")
    print("=" * 50 + "\n")


def get_student_data():
    students = {}

    while True:
        name = input("Enter student name (or 'done'): ").strip()

        if name.lower() == "done":
            break

        if not name:
            print("Please enter a valid name.")
            continue

        try:
            score = int(input(f"Enter score for {name}: ").strip())

            if 0 <= score <= 100:
                students[name] = score
                print(f"{name} added successfully.")
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

    return students


def run_example():
    example_data = {
        "John": 70,
        "Kelvin": 85,
        "Mercy": 60
    }

    print("\nUsing example data:")
    for name, score in example_data.items():
        print(f"{name}: {score}")

    student_grade_manager(example_data)


def save_results(student_data, filename="grade_report.txt"):
    try:
        with open(filename, "w") as file:
            file.write("STUDENT GRADE REPORT\n")
            file.write("=" * 30 + "\n\n")

            for name, score in student_data.items():
                file.write(f"{name}: {score}\n")

            average = sum(student_data.values()) / len(student_data)
            file.write(f"\nAverage: {average:.2f}")

        print(f"Report saved to {filename}")
    except:
        print("Error saving file")


if __name__ == "__main__":
    print("\nWELCOME TO STUDENT GRADE MANAGER")

    print("\nChoose an option:")
    print("1. Use example data")
    print("2. Enter your own data")
    print("3. Exit")

    while True:
        choice = input("Enter choice (1/2/3): ").strip()

        if choice == "1":
            run_example()
            break

        elif choice == "2":
            data = get_student_data()

            if data:
                student_grade_manager(data)
            else:
                print("No data entered.")
            break

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")