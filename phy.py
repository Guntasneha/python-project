
# STUDENT ACADEMIC MANAGEMENT SYSTEM
# Python IDLE Project - TXT File Storage

STUDENT_FILE = "students.txt"
COURSE_FILE = "courses.txt"
MARKS_FILE = "marks.txt"
ATTENDANCE_FILE = "attendance.txt"
REPORT_FILE = "reports.txt"

# FILE HANDLING FUNCTIONS 

def read_file(filename):
    try:
        with open(filename, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []


def write_file(filename, lines):
    with open(filename, "w") as file:
        file.writelines(lines)


def valid_text(value):
    return bool(value.strip()) and "|" not in value

# STUDENT CLASS

class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

# STUDENT REGISTRATION

def register_student():
    print("\n--- Student Registration ---")

    student_id = input("Enter Student ID: ").strip()

    students = read_file(STUDENT_FILE)

    for line in students:
        data = line.strip().split("|")
        if data[0] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ").strip()

    if not valid_text(name):
        print("Invalid name!")
        return

    try:
        age = int(input("Enter Age: "))
        if age <= 0:
            print("Age must be positive!")
            return
    except ValueError:
        print("Please enter a valid age!")
        return

    course = input("Enter Course Name: ").strip()

    if not valid_text(course):
        print("Invalid course name!")
        return

    student = Student(student_id, name, age, course)

    with open(STUDENT_FILE, "a") as file:
        file.write(
            f"{student.student_id}|{student.name}|"
            f"{student.age}|{student.course}\n"
        )

    print("Student registered successfully!")


# COURSE AND SUBJECT MANAGEMENT

def manage_courses():
    print("\n--- Course Management ---")

    course = input("Enter Course Name: ").strip()

    if not valid_text(course):
        print("Invalid course name!")
        return

    subjects = input(
        "Enter subjects separated by commas: "
    ).strip()

    subject_list = [s.strip() for s in subjects.split(",")]

    if not subjects or any(not valid_text(s) for s in subject_list):
        print("Please enter valid subjects!")
        return

    courses = read_file(COURSE_FILE)

    for i, line in enumerate(courses):
        data = line.strip().split("|", 1)
        if data[0].lower() == course.lower():
            courses[i] = course + "|" + ",".join(subject_list) + "\n"
            write_file(COURSE_FILE, courses)
            print("Course subjects updated!")
            return

    with open(COURSE_FILE, "a") as file:
        file.write(course + "|" + ",".join(subject_list) + "\n")

    print("Course added successfully!")


def get_subjects(course):
    courses = read_file(COURSE_FILE)

    for line in courses:
        data = line.strip().split("|", 1)

        if len(data) == 2 and data[0].lower() == course.lower():
            return [s.strip() for s in data[1].split(",")]

    return []


# FIND STUDENT

def find_student(student_id):
    students = read_file(STUDENT_FILE)

    for line in students:
        data = line.strip().split("|")

        if len(data) == 4 and data[0] == student_id:
            return data

    return None

# MARKS ENTRY

def enter_marks():
    print("\n--- Marks Entry ---")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(student_id)

    if student is None:
        print("Student not found!")
        return

    subjects = get_subjects(student[3])

    if not subjects:
        print("No subjects found. Add course subjects first!")
        return

    print("Available Subjects:", ", ".join(subjects))

    subject = input("Enter Subject Name: ").strip()

    if subject.lower() not in [s.lower() for s in subjects]:
        print("Subject not found in this course!")
        return

    try:
        marks = float(input("Enter Marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Please enter valid marks!")
        return

    records = read_file(MARKS_FILE)
    updated = False

    for i, line in enumerate(records):
        data = line.strip().split("|")

        if (len(data) == 3 and data[0] == student_id
                and data[1].lower() == subject.lower()):
            records[i] = f"{student_id}|{subject}|{marks}\n"
            updated = True
            break

    if updated:
        write_file(MARKS_FILE, records)
    else:
        with open(MARKS_FILE, "a") as file:
            file.write(f"{student_id}|{subject}|{marks}\n")

    print("Marks saved successfully!")

# GET STUDENT MARKS

def get_student_marks(student_id):
    records = read_file(MARKS_FILE)
    result = {}

    for line in records:
        data = line.strip().split("|")

        if len(data) == 3 and data[0] == student_id:
            try:
                result[data[1]] = float(data[2])
            except ValueError:
                continue

    return result

# GRADE CALCULATION

def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    else:
        return "F"


# ATTENDANCE TRACKING

def track_attendance():
    print("\n--- Attendance Tracking ---")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(student_id)

    if student is None:
        print("Student not found!")
        return

    try:
        present = int(input("Enter classes attended: "))
        total = int(input("Enter total classes: "))

        if total <= 0 or present < 0 or present > total:
            print("Invalid attendance values!")
            return

    except ValueError:
        print("Enter valid numbers!")
        return

    records = read_file(ATTENDANCE_FILE)
    updated = False

    for i, line in enumerate(records):
        data = line.strip().split("|")

        if len(data) == 3 and data[0] == student_id:
            records[i] = f"{student_id}|{present}|{total}\n"
            updated = True
            break

    if updated:
        write_file(ATTENDANCE_FILE, records)
    else:
        with open(ATTENDANCE_FILE, "a") as file:
            file.write(f"{student_id}|{present}|{total}\n")

    percentage = (present / total) * 100

    print(f"Attendance: {percentage:.2f}%")


def get_attendance(student_id):
    records = read_file(ATTENDANCE_FILE)

    for line in records:
        data = line.strip().split("|")

        if len(data) == 3 and data[0] == student_id:
            try:
                present = int(data[1])
                total = int(data[2])

                if total > 0:
                    return (present / total) * 100
            except ValueError:
                return 0

    return 0


# STUDENT SEARCH

def search_student():
    print("\n--- Student Search ---")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(student_id)

    if student:
        print("\nStudent Details")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Age:", student[2])
        print("Course:", student[3])
    else:
        print("Student not found!")



# STUDENT ACADEMIC SUMMARY


def get_average(student_id):
    marks = get_student_marks(student_id)

    if not marks:
        return None

    return sum(marks.values()) / len(marks)



# TOPPER IDENTIFICATION


def identify_topper():
    print("\n--- Topper Identification ---")

    students = read_file(STUDENT_FILE)
    topper = None
    highest = -1

    for line in students:
        data = line.strip().split("|")

        if len(data) != 4:
            continue

        average = get_average(data[0])

        if average is not None and average > highest:
            highest = average
            topper = data

    if topper:
        print("Topper Name:", topper[1])
        print("Student ID:", topper[0])
        print("Average Marks:", round(highest, 2))
    else:
        print("No marks available!")



# LOW PERFORMANCE IDENTIFICATION

def identify_low_performance():
    print("\n--- Low Performance Students ---")

    students = read_file(STUDENT_FILE)
    found = False

    for line in students:
        data = line.strip().split("|")

        if len(data) != 4:
            continue

        average = get_average(data[0])

        if average is not None and average < 40:
            print(
                data[1],
                "| ID:", data[0],
                "| Average:", round(average, 2)
            )
            found = True

    if not found:
        print("No low-performance students found.")



# ACADEMIC REPORT GENERATION

def generate_report():
    print("\n--- Academic Report ---")

    student_id = input("Enter Student ID: ").strip()

    student = find_student(student_id)

    if student is None:
        print("Student not found!")
        return

    marks = get_student_marks(student_id)

    if marks:
        average = sum(marks.values()) / len(marks)
        grade = calculate_grade(average)
    else:
        average = 0
        grade = "Not Available"

    attendance = get_attendance(student_id)

    report = []
    report.append("\nSTUDENT ACADEMIC REPORT\n")
    report.append("-----------------------\n")
    report.append(f"Student ID: {student[0]}\n")
    report.append(f"Name: {student[1]}\n")
    report.append(f"Age: {student[2]}\n")
    report.append(f"Course: {student[3]}\n")

    report.append("\nSUBJECT MARKS\n")

    if marks:
        for subject, mark in marks.items():
            report.append(f"{subject}: {mark}\n")
    else:
        report.append("Marks not entered\n")

    report.append(f"\nAverage: {average:.2f}\n")
    report.append(f"Grade: {grade}\n")
    report.append(f"Attendance: {attendance:.2f}%\n")
    report.append("-----------------------\n")

    report_text = "".join(report)

    print(report_text)

    with open(REPORT_FILE, "a") as file:
        file.write(report_text)

    print("Report saved successfully!")


# DISPLAY ALL STUDENTS


def display_students():
    print("\n--- All Registered Students ---")

    students = read_file(STUDENT_FILE)

    if not students:
        print("No student records available!")
        return

    for line in students:
        data = line.strip().split("|")

        if len(data) == 4:
            print(
                "ID:", data[0],
                "| Name:", data[1],
                "| Age:", data[2],
                "| Course:", data[3]
            )


# MAIN MENU

def main():

    while True:

        print("\n================================")
        print(" STUDENT ACADEMIC MANAGEMENT")
        print("================================")

        print("1. Student Registration")
        print("2. Course and Subject Management")
        print("3. Marks Entry")
        print("4. Grade Calculation")
        print("5. Attendance Tracking")
        print("6. Student Search")
        print("7. Topper Identification")
        print("8. Low Performance Identification")
        print("9. Academic Report Generation")
        print("10. Display All Students")
        print("11. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            register_student()

        elif choice == "2":
            manage_courses()

        elif choice == "3":
            enter_marks()

        elif choice == "4":
            student_id = input("Enter Student ID: ").strip()
            average = get_average(student_id)

            if average is not None:
                print("Average Marks:", round(average, 2))
                print("Grade:", calculate_grade(average))
            else:
                print("No marks available!")

        elif choice == "5":
            track_attendance()

        elif choice == "6":
            search_student()

        elif choice == "7":
            identify_topper()

        elif choice == "8":
            identify_low_performance()

        elif choice == "9":
            generate_report()

        elif choice == "10":
            display_students()

        elif choice == "11":
            print("Thank you for using the application!")
            break

        else:
            print("Invalid choice! Please select 1 to 11.")


# START THE APPLICATION

if __name__ == "__main__":
    main()
