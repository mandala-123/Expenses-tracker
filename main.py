import json

class ExpenseTracker:
    def __init__(self):
        try:
            with open("expenses.json", "r") as file:
                self.expense = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.expense = []

    def generate_id(self):
        if not self.expense:
            return 1
        return max(e["ID"] for e in self.expense) + 1

    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Invalid amount!")
            return

        category = input("Enter category: ")
        note = input("Enter note: ")
        date = input("Enter date (YYYY-MM-DD): ")

        expense = {
            "ID": self.generate_id(),
            "Amount": amount,
            "Category": category,
            "Note": note,
            "Date": date
        }

        self.expense.append(expense)
        print("Expense added successfully!\n")

    def view_expenses(self):
        if not self.expense:
            print("No expenses found.")
            return

        print("\n----- All Expenses -----")
        print("ID | Amount | Category | Note | Date")
        print("--------------------------------------")

        for e in self.expense:
            print(f"{e['ID']} | {e['Amount']} | {e['Category']} | {e['Note']} | {e['Date']}")

    def total_spending(self):
        total = sum(e["Amount"] for e in self.expense)
        print("Total Spending:", total)

    def delete_expense(self, exp_id):
        for e in self.expense:
            if e["ID"] == exp_id:
                self.expense.remove(e)
                print("Expense deleted successfully!")
                return
        print("Expense not found!")

    def filter_category(self, cat):
        found = False
        print("\n----- Filtered Expenses -----")

        for e in self.expense:
            if e["Category"].lower() == cat.lower():
                print(f"{e['ID']} | {e['Amount']} | {e['Category']} | {e['Note']} | {e['Date']}")
                found = True

        if not found:
            print("No matching category found.")

    def save_exit(self):
        with open("expenses.json", "w") as file:
            json.dump(self.expense, file, indent=4)
        print("Data saved successfully! Goodbye!")


# ===== Main Program =====
obj = ExpenseTracker()

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spending")
    print("4. Filter by Category")
    print("5. Delete Expense")
    print("6. Save & Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        obj.add_expense()

    elif choice == "2":
        obj.view_expenses()

    elif choice == "3":
        obj.total_spending()

    elif choice == "4":
        cat = input("Enter category: ")
        obj.filter_category(cat)

    elif choice == "5":
        try:
            exp_id = int(input("Enter expense ID to delete: "))
            obj.delete_expense(exp_id)
        except ValueError:
            print("Please enter a valid number.")

    elif choice == "6":
        obj.save_exit()
        break

    else:
        print("Invalid choice! Try again.")