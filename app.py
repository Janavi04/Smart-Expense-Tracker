
print("===== SMART EXPENSE TRACKER =====")

income = int(input("Enter your monthly income: "))

total_expense = 0

number = int(input("How many expenses do you want to add? "))

for i in range(number):

    print("Enter expense", i + 1)

    category = input("Enter category: ")

    amount = int(input("Enter amount: "))

    total_expense = total_expense + amount

balance = income - total_expense

print("")
print("===== MONEY SUMMARY =====")
print("Income: Rs.", income)
print("Total Expenses: Rs.", total_expense)
print("Remaining Balance: Rs.", balance)
