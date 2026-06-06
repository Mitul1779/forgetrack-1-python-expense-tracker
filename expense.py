from datetime import date
def add():                  #adding expenses
    amount = input("Enter amount: ")
    print ("Choose category \n 1. Food \n 2. Transport \n 3. Entertainment \n 4. Other")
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
    for expense in expenses:
        print(expense)
def category_filter():
    pass
def menu():
    pass

expenses = []

while True:
    menu()

    choice = input("Your choice: ")

    match choice:
        case "1":
            expense = add()
            if expense:
                expenses.append(expense)
            print(expenses)
        case "2":
            view()
        case "3":
            category_filter()
        case "4":
            break
        case _:
            print("Invalid choice")
