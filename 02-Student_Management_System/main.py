

from Students import Student


def menu():
    while True:
        print("###########   Welcome to the Student Management System   ###############")
        print("1. Add Student")
        print("2. update marks")
        print("3. Show all students")
        print("4. Exit")



        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            Student.add_students()
        elif choice == '2':
            Student.update_student_marks()
        elif choice == '3':
            Student.show_all_students()
        elif choice == '4':
            print("Exiting the student management system. Thank you!\n")
            break
        else:
            print("Invalid choice. Please try again.")
 


if __name__ == "__main__":
    menu()