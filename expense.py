import json
json_file = "expense.json"
class Expense():

    def __init__(self):
        self.expenses = self.load_expense()
        

    def __iter__(self):
        return iter(self.expenses)
    
    
    def create_json_file(self):
        with open(json_file, "w") as file:
            json.dump([],file)


    def load_expense(self):
        try:
            with open(json_file, "r") as file:
                payload = json.load(file)
                self.expenses = payload
                return self.expenses
        except FileNotFoundError:
            self.create_json_file()

            with open (json_file , "r") as file:
                payload = json.load(file)
                return payload


    def add_expense(self,description:str, amount:float):
        new_expense = {
            "description": description.strip().title(),
            "amount"     : float(amount)
        }
        self.expenses.append(new_expense)
    

    def delete_expense(self,description):
        for index,item in enumerate(self.expenses):
            if description == item["description"]:
                popped_item = self.expenses.pop(index)
                self.save_expense(json_file)
                print(f"{description} has been deleted from your expenses")
                return popped_item
        return {"error": f"'{description}' not found"}
        
        
    def save_expense(self):
        with open(json_file, "w") as file:
            json.dump(self.expenses,file, indent=4)


    def view_expense(self):
        if not self.expenses:
            print("You currently have no expenses, add expense")
        else:
            for expense in self.expenses:
                title = expense["description"]
                price = expense["amount"] 
                print (f"\n{title} | {price}\n--------------------")


    def get_total(self):
        if not self.expenses:
            print("You currently have no expenses, add expense")
        else:
            price = []
            for expense in self.expenses:
                price.append(expense["amount"] )
            print(f"the value of your total expense is {sum(price)}")


if __name__ == "__main__":
    expense = Expense()

    # expense.view_expense()
    tray = input("Enter: ")

    for index,item in enumerate(expense):
        if item["description"] == tray:
            print(index)
        

    

    




        
    















# create a class for expensse that inits name and amount should have add, view and delete, when an expense is 
# deleted, it should pass to transactions with a status paid.
    
