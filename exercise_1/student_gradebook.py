

def student_gradebook():
    """=== STUDENT GRADEBOOK MANAGER ==="""
    students = {
        
    }

    def add_student():
        name = input("Enter student name: ").strip()
        if name in students:
            print("Student already exists.")
            return
        students[name] = []
        print(f"Student '{name}' added.")

    def add_grade():
        name = input("Enter student name: ").strip()
        if name not in students:
            print("Student does not exist.")
            return
        grades_input = input("Enter grades separated by spaces: ")
        try:
            grades = [float(g) for g in grades_input.split()]
            students[name].extend(grades)
            print(f"Added grades {grades} to {name}.")
        except ValueError:
            print("Invalid grade input.")

    def view_student_report():
        name = input("Enter student name: ").strip()
        if name not in students or not students[name]:
            print(f"No grades available for {name}.")
            return
        grades = students[name]
        average = sum(grades) / len(grades)
        if average >= 90:
            letter = 'A'
        elif average >= 80:
            letter = 'B'
        elif average >= 70:
            letter = 'C'
        elif average >= 60:
            letter = 'D'
        else:
            letter = 'F'
        print(f"{name}'s Average: {average:.2f} (Grade: {letter})")
        print(f"Grades: {grades}")

   

    def class_statistics():
     # Pre-populate with at least 3 students
     if len(students) < 3:
        students.update({
            "Tracy": [85, 90, 78],
            "Jacy": [92, 88, 95],
            "Archley": [70, 75, 80]
        })    
        all_grades = []
        for grades in students.values():
            all_grades.extend(grades)
        if not all_grades:
            print("No grades available for class statistics.")
            return
        class_average = sum(all_grades) / len(all_grades)
        highest_student = max(
            students.items(),
            key=lambda x: sum(x[1]) / len(x[1]) if x[1] else float('-inf')
        )
        lowest_student = min(
            students.items(),
            key=lambda x: sum(x[1]) / len(x[1]) if x[1] else float('inf')
        )
        print(f"Class average: {class_average:.2f}")
        print(f"Highest performing student: {highest_student[0]} ({sum(highest_student[1])/len(highest_student[1]):.2f})")
        print(f"Lowest performing student: {lowest_student[0]} ({sum(lowest_student[1])/len(lowest_student[1]):.2f})")
        print(f"Highest grade: {max(all_grades)}")
        print(f"Lowest grade: {min(all_grades)}")

    while True:
        print("\n=== STUDENT GRADEBOOK MANAGER ===")
        print("1. Add Student")
        print("2. Add Grade")
        print("3. View Student Report")
        print("4. Class Statistics")
        print("5. Exit")
        choice = input("Choice: ").strip()
        if choice == '1':
            add_student()
        elif choice == '2':
            add_grade()
        elif choice == '3':
            view_student_report()
        elif choice == '4':
            class_statistics()
        elif choice == '5':
            print("Exiting Gradebook Manager.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    student_gradebook()
