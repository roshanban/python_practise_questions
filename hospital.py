# Hospital Patient Record------------
# Ask total number of patients
patients_num = int(input("Enter total number of patients: "))
patients = []

for i in range(patients_num):
    print(f"\nEnter details for patient {i+1}")
    name = input("Enter patient's name: ")
    age = int(input("Enter patient's age: "))
    bill_amount = float(input("Enter bill amount: "))

    # Discount calculation
    if age >= 60:
        discount = bill_amount * 0.20  # 20% discount
    else:
        discount = bill_amount * 0.10  # 10% discount

    # Final bill after discount
    final_bill = bill_amount - discount

    # Store patient details in list
    patients.append({
        "name": name,
        "age": age,
        "bill_amount": bill_amount,
        "discount": discount,
        "final_bill": final_bill
    })

# Display all patients' bills
print("\n================ PATIENT BILLS ================")
for pat in patients:
    print(f"\nName: {pat['name']}")
    print(f"Age: {pat['age']}")
    print(f"Original Bill: {pat['bill_amount']}")
    print(f"Discount: {pat['discount']}")
    print(f"Final Bill: {pat['final_bill']}")

# Find patient with highest final bill (without lambda)
highest_paid = patients[0]  # start with first patient
for pat in patients:
    if pat["final_bill"] > highest_paid["final_bill"]:
        highest_paid = pat

print("\n================ HIGHEST BILL PATIENT ================")
print(f"Name: {highest_paid['name']}")
print(f"Final Bill: {highest_paid['final_bill']}")
