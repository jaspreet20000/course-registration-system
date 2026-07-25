#(check existing files or create it)
import os

#(Create text files)
Student_File = "students.txt"
Course_File = "courses.txt"
Enrollment_File = "enrolls.txt"

#(Create a file if there's no existing file)
for file in [Student_File, Course_File, Enrollment_File]:
    if not os.path.exists(file):
        open(file, "w").close() #w~create new file; close() to create w/o contents

# (Register new students)
def new_student():
    student_id = input("Enter your Sunway Student ID: ").upper()

    # Check for duplicates
    with open(Student_File, "r") as file: #checking for duplicates
        for line in file:
            if line.strip().split(",")[0] == student_id:
                print("Student already registered!")
                return

    name = input("Enter Student Name: ").upper()

    while True:
        contact = input("Enter Student Contact Number [+60]: ").strip()
        if contact.isdigit() and 9 <= len(contact) <= 10: #ensure phone number given is between 9-10 digits
            break
        else:
            print("Invalid Phone Number")

    with open(Student_File, "a") as file: #a~add into txt files
        file.write(f"{student_id},{name},{contact}\n") #\n~seperate the entry

    print("Student Registered Successfully!")

# (Register new courses)
def new_course():
    course_id = input("Enter Course ID: ").upper()

    with open(Course_File, "r") as file: #checking for duplicates
        for line in file:
            if line.strip().split(",")[0] == course_id:
                print("Course already registered!")
                return

    course_name = input("Enter Course Name: ").upper()
    
    while True:
        try:
            max_seats = int(input("Enter Maximum Number of Seats: "))
            if max_seats > 0:
                break
            else:
                print("Seats must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    with open(Course_File, "a") as file:
        file.write(f"{course_id},{course_name},{max_seats}\n") #CSV:comma seperate value format

    print("Course Registered Successfully!")

#(Enroll student into course)
def enroll_course():
    student_id = input("Enter your Sunway Student ID: ").upper()
    course_id = input("Enter Course ID: ").upper()

    # Check if student exists
    student_exists = False
    with open(Student_File, "r") as file: #checking for duplicates
        for line in file:
            if line.strip().split(",")[0] == student_id:
                student_exists = True
                break

    if not student_exists:
        print("Student ID not found! Please register first.")
        return

    # Check if already enrolled
    with open(Enrollment_File, "r") as file:
        for line in file:
            if line.strip().split(",")[:2] == [student_id, course_id]:
                print("Student is already enrolled in this course!")
                return

    courses = [] #create empty list to store
    enrolled = False #assume they didnt enroll first
    course_found = False #assume there's no course

    #Read available courses from file
    with open(Course_File, "r") as file:
        for line in file:
            data = line.strip().split(",")
            if len(data) == 3: #to ensure there's 3 parts n prevent error
                c_id, c_name, seats = data
                courses.append({"Course ID": c_id, "Course Name": c_name, "Seats Available": int(seats)})

#Check and update seat availability
    for course in courses:
        if course["Course ID"] == course_id:
            course_found = True
            if course["Seats Available"] > 0:
                course["Seats Available"] -= 1 # reduce available seats
                enrolled = True #if rules match, change status into enrolled
            else:
                print("Sorry! Selected Course Has Reached Maximum Capacity.")
            break

    if not course_found:
        print("ERROR! Course Not Found.")
        return

    # Update course file
    if enrolled:
        with open(Course_File, "w") as file:
            for course in courses:
                file.write(f"{course['Course ID']},{course['Course Name']},{course['Seats Available']}\n")

        # Record enrollment
        with open(Enrollment_File, "a") as file:
            file.write(f"{student_id},{course_id}\n")

        print("Congrats! Successfully Enrolled.")

#(students to drop course)
def drop_course():
    student_id = input("Enter your Sunway Student ID: ").upper()
    course_id = input("Enter Course ID: ").upper()

    enrollments = []
    dropped = False
    
    with open(Enrollment_File, "r") as file:
        for line in file: #extracting info from file
            if line.strip().split(",")[:2] == [student_id, course_id]:
                dropped = True
            else:
                enrollments.append(line.strip())

    if not dropped:
        print("Enrollment record NOT found.")
        return

    # Update enrollments file
    with open(Enrollment_File, "w") as file:
        for enrollment in enrollments:
            file.write(enrollment + "\n")

    # Update available seats
    courses = []
    with open(Course_File, "r") as file:
        for line in file:
            c_id, c_name, seats_available = line.strip().split(",")
            courses.append({"Course ID": c_id, "Course Name": c_name, "Seats Available": int(seats_available)})

    for course in courses:
        if course["Course ID"] == course_id:
            course["Seats Available"] += 1 #increase available seats
            break  # Stop after update
    
    with open(Course_File, "w") as file:
        for course in courses:
            file.write(f"{course['Course ID']},{course['Course Name']},{course['Seats Available']}\n")

    print("Course has been dropped!")

# (View available courses)
def view_course():
    print("\nAvailable Courses:")
    print("(Course ID) | (Course Name) | (Seats Available)")

    with open(Course_File, "r") as file:
        for line in file:
            print(line.strip().upper())

    print()

# (View student information)
def student_info():
    print("\nStudent Information:")
    print("(Student ID) | (Student Name) | (Contact Number[+60])")

    with open(Student_File, "r") as file:
        for line in file:
            print(line.strip().upper())

    print()

# (Main menu)
def main_menu():
    while True:
        print("\nWelcome to Sunway Uni Course Registration System!")
        print("[1] Add a new student")
        print("[2] Add a new course")
        print("[3] Enroll in a course")
        print("[4] Drop a course")
        print("[5] View available courses")
        print("[6] View student information")
        print("[7] Exit")

        option = input("Choose one of the options above for further assistance (^_^) :")

        if option == "1":
            new_student()
        elif option == "2":
            new_course()
        elif option == "3":
            enroll_course()
        elif option == "4":
            drop_course()
        elif option == "5":
            view_course()
        elif option == "6":
            student_info()
        elif option == "7":
            print("Goodbye! Have a nice day :D")
            break
        else:
            print("Invalid selection. Please choose again.")

# Run mm
main_menu()
