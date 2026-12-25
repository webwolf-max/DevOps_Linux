# 2. Student Grades
# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student's grade.
# Print all student grades.
# Use a dictionary and basic operations with if / else.

student_grades = {'Alice': 85, 'Bob': 92, 'Charlie': 78}

print('Initial student grades:')
print(student_grades)
student_grades['Jigi']=94
student_grades['Bob']=70

def add_Student(name,grade):
    if name in student_grades:
        print(f"{name} already exists.")
    else:
        student_grades[name]=grade
        print("Student added")

def update_grade(name, grade):
    if name in student_grades:
        student_grades[name] = grade
        print("Grade updated")
    else:
        print(f"{name} does not exist.")

def print_grades():
    for name, grade in student_grades.items():
        print(f"{name}: {grade}")

add_Student('David', 88)
update_grade('Alice', 90)
print_grades()
