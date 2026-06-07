from datetime import date
def category_list():
    print ("Choose category \n 1. Food \n 2. Transport \n 3. Entertainment \n 4. Other")
def add():                  #adding expenses
    amount = float(input("Enter amount: "))
    category_list()
    choice = input("Your choice: ")
    match choice:
        case "1":
            category = "Food"
        case "2":
            category = "Transport"
        case "3":
            category = "Entertainment"
        case "4":
            category = "Other"
        case _:
            print ("Invalid choice!")
            return
    note = input("Note: ")
    today = date.today()
    user_data = {"date": today, "amount": amount , "category": category  , "note": note }
    return user_data
def view(expenses):             #viewing expenses
    total = 0
    print("Date | Category | Amount | Note")
    print("-" * 40)
    for expense in expenses:
        print(
            f"{expense['date']} | "
            f"{expense['category']} | "
            f"{expense['amount']} | "
            f"{expense['note']}"
        )
        total += float(expense["amount"])
    print(f"Total expenses: {total}")
def category_filter(expenses):             #filtering by category
    category_list()
    choice = input("Your choice: ")
    match choice:
        case "1":
            category = "Food"
        case "2":
            category = "Transport"
        case "3":
            category = "Entertainment"
        case "4":
            category = "Other"
        case _:
            print ("Invalid choice!")
            return
    filtered_expenses = [expense for expense in expenses if expense["category"] == category]
    view(filtered_expenses)
def menu():
    print("1. Add expense")
    print("2. View expenses")
    print("3. Filter by category")
    print("4. Exit")
def save_to_file(expenses):
    with open("expenses.csv", "a") as file:
        for expense in expenses:
            file.write(f"{expense['date']},{expense['amount']},{expense['category']},{expense['note']}\n")

def load_expenses():
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                date, amount, category, note = line.strip().split(",")
                expenses.append({"date": date, "amount": amount, "category": category, "note": note})
    except FileNotFoundError:
        pass
    return expenses

expenses = load_expenses()

while True:
    menu()

    choice = input("Your choice: ")

    match choice:
        case "1":
            expense = add()
            if expense:
                expenses.append(expense)
                save_to_file([expense])
        case "2":
            view(expenses)
        case "3":
            category_filter(expenses)
        case "4":
            break
        case _:
            print("Invalid choice")
