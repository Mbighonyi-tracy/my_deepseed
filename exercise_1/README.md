
## 🏆 Exercise 1: Student Gradebook Manager
**Time: 20 minutes**

### 📂 Setup
Create folder `exercise_1/` with file `student_gradebook.py`

### 🎯 Challenge
Build a gradebook that calculates student averages and determines letter grades.

### 📋 Requirements
1. Store student data in a dictionary format: `{"name": [list_of_grades]}`
2. Create a menu system with options:
   - Add new student
   - Add grade to existing student
   - View student average and letter grade
   - Display class statistics
   - Exit
3. Calculate letter grades: A(90+), B(80-89), C(70-79), D(60-69), F(<60)
4. Show class average and highest/lowest performing student

### code structure and explanation
My code is made up of 5 functions and i will be explaning the role of each and how it works

 Step 1: Defining the student_gradebook function:
     - This defines a function student_gradebook that will manage a gradebook for students.
     - The students dictionary will store student names as keys and their grades as values.

Step 2: Defining the add_student function:      
- This function adds a new student to the gradebook.
- It prompts the user to enter a student name and checks if the student already exists in the students dictionary.
- If the student exists, it prints an error message and returns without adding the student.
- If the student doesn't exist, it adds the student to the students dictionary with an empty list of grades.

Step 3: Defining the add_grade function:
- This function adds grades to an existing student in the gradebook.
- It prompts the user to enter a student name and checks if the student exists in the students dictionary.
- If the student exists, it prompts the user to enter grades separated by spaces and attempts to convert the input to a list of floats.
- If the input is valid, it adds the grades to the student's list of grades.
- If the input is invalid (e.g., non-numeric characters), it prints an error message.

Step 4: Defining the view_student_report function:
- This function generates a report for a student, including their average grade and letter grade.
- It prompts the user to enter a student name and checks if the student exists in the students dictionary and has grades.
- If the student exists and has grades, it calculates the average grade and determines the corresponding letter grade.
- It prints out the student's average grade, letter grade, and list of grades.










     


