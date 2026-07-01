from income import Income
from expense import Expense
from transaction import Transaction
import json 


def show_menu():
        return int(input("\n1. Add Income\n2. Add Expense\n3. View Expenses\n4. View Total Expenses\n5. Delete Paid Expense\n6. View Transactions\n7. Income Balance\n8. Exit\n"))
       

  
income = Income()
expense = Expense()
transaction = Transaction()


# expense.view_expense()
        


while True:
    try:
        operation = show_menu()
        if operation not in [1,2,3,4,5,6,7,8]:
            print("invalid operation")

        if operation == 1:
            while True:
                try:
                    print(income.balance())
                    credit = int(input("How much do you want to add to income: "))
                    if credit < 0:
                        print("you cannot add a negative number")
                        continue
                    income.add_to_income(credit)
                    break
                except ValueError:
                    print("Income must be a number")
                    continue

        if operation == 2:
            while True:
                description = input("Add expense name: ")
                if not description:
                    print("You must add expense name")
                    continue
                while True:
                    try:
                        amount = int(input("Add amount: "))
                        if amount < 0:
                            print("amount cannot be negative")
                            continue
                        expense.add_expense(description,amount)
                        print("expense has been added")
                        expense.save_expense()
                        break
                        
                    except ValueError:
                        print("Invalid amount, amount should only contain numbers")
                break

        elif operation == 3:
            expense.view_expense()


        elif operation == 4:
            expense.get_total()
            


        elif operation == 5: 
            lookup = input("Enter expense: ").title()
            entry = expense.delete_expense(lookup)
            transaction.add_transaction(entry)
            transaction.save_transactions()


        elif operation == 6:
            transaction.view_transactions()

        elif operation == 7:
            debit = transaction.get_total()
            income.remove_from_income(debit)
            balance = income.balance()
            print (f"you have {balance} left of your income")


        elif operation == 8:
            print("\nExiting.............\nGoodbye")
            break
            
                
            
                



    except ValueError:
         print("Invalid operation please select from the menu")









