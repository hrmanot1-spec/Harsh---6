students = []
all_subjects = set()

def display_welcome():
    print("=" * 55)
    print("       Welcome to the Student Data Organizer       ")
    print("=" * 55)
    print("This program lets you manage student records.")
    print("You can add, view, update, and delete students.\n")

def collect_student_data():
    print("\n--- Enter Student Details ---")
    name = input("Name: ").strip()
    age = int(input("Age: ").strip())
    grade = float(input("Grade (e.g. 10.5): ").strip())
    subjects_input = input("Subjects (comma-separated): ").strip()
    student_id = input("Student ID: ").strip()
    dob = input("Date of Birth (DD/MM/YYYY): ").strip()

    id_dob_tuple = (student_id, dob)
    subjects_set = {s.strip() for s in subjects_input.split(",")}
    all_subjects.update(subjects_set)

    student = {
        "id_dob": id_dob_tuple,
        "name": name,
        "age": age,
        "grade": grade,
        "subjects": subjects_set,
    }

    students.append(student)
    print(f"\nStudent '{name}' (ID: {student_id}) added successfully!")

def display_all_students():
    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 55)
    print(f"{'All Student Records':^55}")
    print("=" * 55)

    for i, s in enumerate(students, 1):
        sid, dob = s["id_dob"]
        print(f"\n[{i}] Student ID : {sid}")
        print("    Name      : {}".format(s["name"]))
        print("    Age       : %d" % s["age"])
        print(f"    Grade     : {s['grade']}")
        print(f"    DOB       : {dob}")
        print(f"    Subjects  : {', '.join(sorted(s['subjects']))}")

    print("=" * 55)

def update_student():
    sid = input("\nEnter Student ID to update: ").strip()
    for s in students:
        if s["id_dob"][0] == sid:
            print(f"Updating record for: {s['name']}")
            print("  1. Update Age")
            print("  2. Update Subjects")
            choice = input("Choose field to update (1/2): ").strip()

            if choice == "1":
                s["age"] = int(input("New age: ").strip())
                print("Age updated.")
            elif choice == "2":
                new_subjects_input = input("New subjects (comma-separated): ").strip()
                new_subjects = {sub.strip() for sub in new_subjects_input.split(",")}
                s["subjects"] = new_subjects
                all_subjects.update(new_subjects)
                print("Subjects updated.")
            else:
                print("Invalid choice.")
            return

    print(f"No student found with ID: {sid}")

def delete_student():
    sid = input("\nEnter Student ID to delete: ").strip()
    for i, s in enumerate(students):
        if s["id_dob"][0] == sid:
            name = s["name"]
            del students[i]
            print(f"Student '{name}' (ID: {sid}) deleted.")
            return

    print(f"No student found with ID: {sid}")

def display_subjects():
    if not all_subjects:
        print("\nNo subjects recorded yet.")
        return
    print("\n--- Unique Subjects Offered ---")
    for subj in sorted(all_subjects):
        print(f"  {subj}")

def main():
    display_welcome()

    while True:
        print("\n========= MENU =========")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Update Student Information")
        print("4. Delete Student")
        print("5. Display Subjects Offered")
        print("6. Exit")
        print("========================")

        option = input("Choose an option (1-6): ").strip()

        if option == "1":
            collect_student_data()
        elif option == "2":
            display_all_students()
        elif option == "3":
            update_student()
        elif option == "4":
            delete_student()
        elif option == "5":
            display_subjects()
        elif option == "6":
            print("\nThank you for using the Student Data Organizer. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()