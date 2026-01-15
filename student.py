# Step 1: Ask how many students
num_students = int(input("How many students are there? "))
students = []

# Step 2: Loop to take input for each student
for i in range(num_students):
    print(f"\nEnter details for student {i+1}:")
    name = input("Enter student name: ")
    
    marks = []
    for j in range(5):
        mark = float(input(f"Enter mark for subject {j+1}: "))
        marks.append(mark)
    
    # Step 3: Calculate total, percentage, grade
    total = sum(marks)
    percentage = (total / 500) * 100  # 5 subjects each out of 100
    
    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "Fail"
    
    # Step 4: Store student info in a dictionary
    student = {
        "name": name,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade
    }
    
    students.append(student)

# Step 5: Display each student’s result
print("\n--- Student Results ---")
for student in students:
    print(f"\nName: {student['name']}")
    print(f"Marks: {student['marks']}")
    print(f"Total: {student['total']}")
    print(f"Percentage: {student['percentage']:.2f}%")
    print(f"Grade: {student['grade']}")

# Step 6: Find class topper
topper = max(students, key=lambda x: x['percentage'])

# Step 7: Calculate average class percentage
average_percentage = sum(student['percentage'] for student in students) / num_students

# Step 8: Display topper and average
print("\n--- Class Summary ---")
print(f"Class Topper: {topper['name']} with {topper['percentage']:.2f}%")
print(f"Average Class Percentage: {average_percentage:.2f}%")
