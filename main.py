#welcome message
print("WELCOME TO EXPENSE TRACKER")
expenseList = []  #list of expenses in a dictionary form.

while True:
    print("====MENU====")
    print("1. Add Expenses")
    print("2. View all expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = int(input("enter your choice:"))
    if(choice == 1):
        date = input("Write the date when you made the expense:")
        category = input("write the category of your expense(food, travel, makeup):")
        description = input("Write the description of your expense in detail:")
        amount = float(input("Enter the amount of your expense:"))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expenseList.append(expense)
        print("Expense is added successfully.")
    
    elif(choice == 2):
        if(len(expenseList)==0):
            print("There is no expense.")
        else:
            print("Your All Expenses:")
            count = 1
            for eachExpense in expenseList:
                print(f"Expense no {count} is : {eachExpense["date"]}, {eachExpense["category"]},{eachExpense["description"]}, {eachExpense["amount"]}")
                count+=1

    elif(choice == 3):
        total = 0
        for eachExpense in expenseList:
            total = total + eachExpense["amount"]
        print("Total Amount:", total)

    elif(choice == 4):
        print("Thankyou for visiting our system.")
    else:
        print("invalid choice. please try again.")