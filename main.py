expenses = {
    "Food": 1200,
    "Transport": 800,
    "Entertainment": 500,
    "Shopping": 1500,
    "Utilities": 950
}

print("Monthly Expenses")
for category, amount in expenses.items():
    print(f"{category}: R{amount}")

total_expenses = sum(expenses.values())
print(f"\nTotal Spendings: R{total_expenses}")

highest_category = max(expenses, key=expenses.get)
print(f"Highest Spending: {highest_category} with R{expenses[highest_category]}") 

lowest_category = min(expenses, key=expenses.get)
print(f"Lowest Spending: {lowest_category} with R{expenses[lowest_category]}")

print("\nExpense Analysis")
for category, amount in expenses.items():
    percentage = (amount / total_expenses) * 100
    print(f"{category}: R{amount} ({percentage:.2f}%)")


def expense_level(amount):
    if amount >= 1200:
        analysis = "High"
    elif 500 <= amount < 1200:
        analysis = "Medium"
    else:
        analysis = "Low"
    return analysis
    
    
print("\nExpense levels")
for category, amount in expenses.items():
    print(f"{category}: R{amount} -> {expense_level(amount)}")

    