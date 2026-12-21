import csv
import os

STUDENT_FILE = "students.csv"
EXAM_FILE = "exams.csv"
MARKS_FILE = "marks.csv"


# Read data from CSV file
def read_data(filename):
    if not os.path.exists(filename):
        return []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


# Save data into CSV file
def save_data(filename, fields, data):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(data)


# Add Student
def add_student():
    students = read_data(STUDENT_FILE)

    roll = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll"] == roll:
            print("Student already exists!")
            return

    name = input("Enter Student Name: ").strip()
    branch = input("Enter Branch: ").strip()

    if not roll or not name or not branch:
        print("All fields are required!")
        return

    students.append({
        "roll": roll,
        "name": name,
        "branch": branch
    })

    save_data(STUDENT_FILE, ["roll", "name", "branch"], students)
    print("Student added successfully!")


# View Students
def view_students():
    students = read_data(STUDENT_FILE)

    if not students:
        print("No students found!")
        return

    for student in students:
        print("--------------------")
        print("Roll Number:", student["roll"])
        print("Name:", student["name"])
        print("Branch:", student["branch"])


# Create Exam
def create_exam():
    exams = read_data(EXAM_FILE)

    exam_id = input("Enter Exam ID: ").strip()

    for exam in exams:
        if exam["exam_id"] == exam_id:
            print("Exam ID already exists!")
            return

    exam_name = input("Enter Exam Name: ").strip()
    subject = input("Enter Subject: ").strip()

    try:
        maximum = float(input("Enter Maximum Marks: "))
        passing = float(input("Enter Passing Percentage: "))

        if maximum <= 0 or not 0 <= passing <= 100:
            print("Invalid marks or percentage!")
            return

    except ValueError:
        print("Enter numbers only!")
        return

    exams.append({
        "exam_id": exam_id,
        "exam_name": exam_name,
        "subject": subject,
        "maximum": str(maximum),
        "passing": str(passing)
    })

    save_data(
        EXAM_FILE,
        ["exam_id", "exam_name", "subject", "maximum", "passing"],
        exams
    )
    print("Exam created successfully!")


# View Exams
def view_exams():
    exams = read_data(EXAM_FILE)

    if not exams:
        print("No exams available!")
        return

    for exam in exams:
        print("--------------------")
        print("Exam ID:", exam["exam_id"])
        print("Exam Name:", exam["exam_name"])
        print("Subject:", exam["subject"])
        print("Maximum Marks:", exam["maximum"])
        print("Passing Percentage:", exam["passing"], "%")


# Enter or Update Marks
def enter_marks():
    students = read_data(STUDENT_FILE)
    exams = read_data(EXAM_FILE)
    marks_list = read_data(MARKS_FILE)

    roll = input("Enter Student Roll Number: ").strip()
    exam_id = input("Enter Exam ID: ").strip()

    student = next((s for s in students if s["roll"] == roll), None)
    exam = next((e for e in exams if e["exam_id"] == exam_id), None)

    if student is None:
        print("Student not found!")
        return

    if exam is None:
        print("Exam not found!")
        return

    try:
        marks = float(input("Enter Marks Obtained: "))
        maximum = float(exam["maximum"])

        if marks < 0 or marks > maximum:
            print("Invalid marks! Marks must be between 0 and", maximum)
            return

    except ValueError:
        print("Enter valid numeric marks!")
        return

    record = next(
        (m for m in marks_list
         if m["roll"] == roll and m["exam_id"] == exam_id),
        None
    )

    if record:
        record["marks"] = str(marks)
    else:
        marks_list.append({
            "roll": roll,
            "exam_id": exam_id,
            "marks": str(marks)
        })

    save_data(MARKS_FILE, ["roll", "exam_id", "marks"], marks_list)

    percentage = (marks / maximum) * 100
    result = "PASS" if percentage >= float(exam["passing"]) else "FAIL"

    print("\n------ EXAM RESULT ------")
    print("Student Name:", student["name"])
    print("Roll Number:", student["roll"])
    print("Exam:", exam["exam_name"])
    print("Marks:", marks, "/", maximum)
    print("Percentage:", round(percentage, 2), "%")
    print("Result:", result)


# Search Result for One Student
def search_result():
    students = read_data(STUDENT_FILE)
    marks_list = read_data(MARKS_FILE)
    exams = read_data(EXAM_FILE)

    roll = input("Enter Roll Number: ").strip()
    student = next((s for s in students if s["roll"] == roll), None)

    if student is None:
        print("Student not found!")
        return

    print("\nStudent:", student["name"])
    print("Roll Number:", student["roll"])

    found = False

    for mark in marks_list:
        if mark["roll"] == roll:
            exam = next(
                (e for e in exams if e["exam_id"] == mark["exam_id"]),
                None
            )

            if exam:
                obtained = float(mark["marks"])
                maximum = float(exam["maximum"])
                percentage = obtained / maximum * 100
                result = (
                    "PASS"
                    if percentage >= float(exam["passing"])
                    else "FAIL"
                )

                print("------------------------------")
                print("Exam:", exam["exam_name"])
                print("Subject:", exam["subject"])
                print("Marks:", obtained, "/", maximum)
                print("Percentage:", round(percentage, 2), "%")
                print("Result:", result)
                found = True

    if not found:
        print("No examination results found!")


# Show Results of All Students and Overall Summary
def show_all_results():
    students = read_data(STUDENT_FILE)
    exams = read_data(EXAM_FILE)
    marks_list = read_data(MARKS_FILE)

    total_marks = 0
    total_maximum = 0
    total_percentage = 0
    count = 0

    print("\n========== STUDENT RESULT REPORT ==========")

    if not marks_list:
        print("No results available!")
        return

    for mark in marks_list:
        student = next(
            (s for s in students if s["roll"] == mark["roll"]),
            None
        )
        exam = next(
            (e for e in exams if e["exam_id"] == mark["exam_id"]),
            None
        )

        if student and exam:
            obtained = float(mark["marks"])
            maximum = float(exam["maximum"])
            percentage = obtained / maximum * 100

            result = (
                "PASS"
                if percentage >= float(exam["passing"])
                else "FAIL"
            )

            print("\n------------------------------------------")
            print("Student Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Exam Name:", exam["exam_name"])
            print("Subject:", exam["subject"])
            print("Marks:", obtained, "/", maximum)
            print("Percentage:", round(percentage, 2), "%")
            print("Result:", result)

            total_marks += obtained
            total_maximum += maximum
            total_percentage += percentage
            count += 1

    if count > 0:
        overall_percentage = (
            total_marks / total_maximum * 100
            if total_maximum else 0
        )
        average_percentage = total_percentage / count

        print("\n============== FINAL SUMMARY ==============")
        print("Total Result Records:", count)
        print("Total Marks Obtained:", total_marks, "/", total_maximum)
        print("Total Percentage:", round(overall_percentage, 2), "%")
        print("Average Percentage:", round(average_percentage, 2), "%")
        print("===========================================")
    else:
        print("No complete student result records found!")


# Main Menu
def main():
    while True:
        print("\n================================")
        print("       EXAM MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Create Exam")
        print("4. View Exams")
        print("5. Enter / Update Marks")
        print("6. Search Student Result")
        print("7. Show All Student Results")
        print("8. Exit")
        print("================================")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            create_exam()
        elif choice == "4":
            view_exams()
        elif choice == "5":
            enter_marks()
        elif choice == "6":
            search_result()
        elif choice == "7":
            show_all_results()
        elif choice == "8":
            print("Thank you for using the system!")
            break
        else:
            print("Invalid Choice! Try Again.")


if __name__ == "__main__":
    main()
