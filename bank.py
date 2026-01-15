# Ask number of customers
num_customers = int(input("Enter number of customers: "))
customers = []

# Collect customer details
for i in range(num_customers):
    print(f"\nEnter details for Customer {i+1}")
    name = input("Enter customer's name: ")
    balance = float(input("Enter account balance: "))

    # Store initial customer data
    customers.append({
        "name": name,
        "balance": balance
    })

# Allow deposit and withdraw for each customer
for customer in customers:
    print(f"\nTransactions for {customer['name']}:")

    # Deposit
    deposit = float(input("Enter amount to deposit: "))
    customer['balance'] += deposit
    print(f"Balance after deposit: {customer['balance']}")

    # Withdraw
    withdraw = float(input("Enter amount to withdraw: "))
    if withdraw <= customer['balance']:
        customer['balance'] -= withdraw
        print(f"Balance after withdrawal: {customer['balance']}")
    else:
        print("Insufficient balance! Withdrawal cancelled.")

# Display final balances
print("\n================ FINAL BALANCES ================")
for customer in customers:
    print(f"Name: {customer['name']}, Balance: {customer['balance']}")

# Find richest customer (without lambda)
richest = customers[0]
for customer in customers:
    if customer['balance'] > richest['balance']:
        richest = customer

print("\n================ RICHEST CUSTOMER ================")
print(f"Name: {richest['name']}, Balance: {richest['balance']}")

# Calculate average balance
total_balance = sum(customer['balance'] for customer in customers)
average_balance = total_balance / num_customers
print(f"\nAverage Balance: {average_balance}")
