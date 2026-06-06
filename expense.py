from datetime import date
def category_list():
    print ("Choose category \n 1. Food \n 2. Transport \n 3. Entertainment \n 4. Other")
def add():                  #adding expenses
    amount = input("Enter amount: ")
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
    for expense in expenses:
        print(expense , "\n")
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


expenses = []

while True:
    menu()

    choice = input("Your choice: ")

    match choice:
        case "1":
            expense = add()
            if expense:
                expenses.append(expense)
        case "2":
            view(expenses)
        case "3":
            category_filter(expenses)
        case "4":
            break
        case _:
            print("Invalid choice")
