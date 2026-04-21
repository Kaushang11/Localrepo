#This is a simple personal finance management tool.
#The program allows the user to:
#   -->Add an expense with details like date, category, description, and amount
#   -->View all records expenses in a clean format
#   -->Calculate total spending so far
#   -->Exit the program gracefully, when the user chooses to.
#All tasks are implemented using loops, if-else, lists, and dictonary.


expensesList=[]
print("Welcome to Expense Tracker : Ped ke paise tod, pitaashree ke nahi")
while True:
    print("====Menu====")
    print("1. Add Expense")
    print("2.View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice= int(input("Please Enter Your Choice: "))
#Adding Expenses********************************************************
    if(choice == 1):
        date=input("Enter the date on which money spent: ")
        category=input("Enter the category(Food/Travel//Makeup/Books/Stationary): ")
        description=input("Enter the expense detail: ")
        amount=float(input("Enter the amount: "))

        expenses={
           "date":date,
           "category":category,
           "description":description,
           "amount":amount
        }
        
        expensesList.append(expenses)
        print("\nEXENSES ADDED SUCCESSFULLY")

#Viewing All Expenses***************************************************
    elif(choice == 2):
        if(len(expensesList)==0):
            print("No money has been expended yet\n")
        else:
            print("========YOUR EXPENSES========")
            count=1
            for eachexpense in expensesList:
                print(f"Expense Number {count} -> {eachexpense["date"]}\n{eachexpense["category"]}\n{eachexpense["description"]}\n{eachexpense["amount"]}")

#Viewing Total Spending*************************************************
    elif(choice==3):
        total=0.0
        for eachexpense in expensesList:
            total+=eachexpense["amount"]

        print("\n TOTAL EXPENSE:",total)
#Exit*******************************************************************
    elif(choice==4):
        print("THANK YOU")
        break
#***********************************************************************
    else:
        print("Please Enter number according to choice given\n(INVALID INPUT")
    
