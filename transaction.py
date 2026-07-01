import json
json_file = "transaction.json"
class Transaction:

    def __init__(self):
        self.transactions = self.load_transactions()


    def create_transaction_file(self):
        with open(json_file , "w") as file:
            json.dump([],file)


    def load_transactions(self):
        try:
            with open (json_file , "r") as file:
                payload = json.load(file)
                self.transactions = payload
                return self.transactions
        except FileNotFoundError:
            self.create_transaction_file()

            with open (json_file , "r") as file:
                payload = json.load(file)
                return payload


    def add_transaction(self,transaction):
        new_transaction = {
                "description" : transaction["description"],
                "amount" :transaction["amount"],
                "status" : "unbalanced"
        }
        self.transactions.append(new_transaction)
        
    def get_total(self):
        if not self.transactions:
            return 0
        else:
            for transaction in self.transactions:
                total = []
                status = transaction["status"]
                if status == "unbalanced":
                    total.append(transaction["amount"])
                    transaction["status"] = "balanced"
            return sum(total)


    def save_transactions(self):
        with open (json_file, "w") as file:
            json.dump(self.transactions,file,indent=4)


    def view_transactions(self):
        if not self.transactions:
            print("You currently have no expenses, add expense")
        else:
            for transaction in self.transactions:
                title = transaction["description"]
                price = transaction["amount"] 
                status = transaction["status"]
                print (f"\n{title} | {price} | {status}\n--------------------")
