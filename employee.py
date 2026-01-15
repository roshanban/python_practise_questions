# Employee Salary System----------------
num_employee = int(input("Enter Total employee numbers "))
employee = []
for i in range(num_employee):
    print(f"\nEnter details for Employee {i+1}:")
    name = input("Enter Employee's name: ")
    basic_salary = float(input("Enter basic salary: "))


    # Calculate HRA, DA, and Gross Salary
    hra = basic_salary * 0.20
    da = basic_salary * 0.10
    gross_salary = basic_salary + hra + da
    print(gross_salary)


    # Decide grade based on gross salary
    if gross_salary >= 60000:
        grade = "A"
    elif gross_salary >= 40000:
        grade = "B"
    else:
        grade = "C"

# Store employee details in a dictionary
    employee.append({
        "name": name,
        "basic_salary": basic_salary,
        "hra": hra,
        "da": da,
        "gross_salary": gross_salary,
        "grade": grade
    })
print("\n================= SALARY SLIPS =================")
for emp in employee:
    print("\n--- Salary Slip ---")
    print(f"Name: {emp['name']}")
    print(f"Basic Salary: {emp['basic_salary']}")
    print(f"HRA: {emp['hra']}")
    print(f"DA: {emp['da']}")
    print(f"Gross Salary: {emp['gross_salary']}")
    print(f"Grade: {emp['grade']}")

    # Find highest paid employee
highest_paid = max(employee, key=lambda x: x["gross_salary"])
print("\n================ HIGHEST PAID EMPLOYEE ================")
print(f"Name: {highest_paid['name']}")
print(f"Gross Salary: {highest_paid['gross_salary']}")

# Calculate average salary
average_salary = sum(emp["gross_salary"] for emp in employee) / num_employee
print("\nAverage Salary of Employee:", average_salary)