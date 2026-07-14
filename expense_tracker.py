# ---------------------------------------
# Project 2: Expense Tracker
# Name: Abhay Singh Rajawat
# ---------------------------------------

total = 0

print("===== Expense Tracker =====")
print("Type 'quit' to stop entering expenses.\n")

while True:
    expense = input("Enter expense amount: ")

    if expense.lower() == "quit":
        break

    try:
        amount = float(expense)

        if amount < 0:
            print("Expense cannot be negative.")
            continue

        total += amount
        print(f"Current Total: ₹{total:.2f}")

    except ValueError:
        print("Invalid input! Please enter a valid number.")

print("\n========== SUMMARY ==========")
print(f"Total Expense: ₹{total:.2f}")
print("Thank you for using Expense Tracker!")