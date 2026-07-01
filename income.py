import json
json_file = "income.json"
class Income():

    def __init__(self):
        self.income = self.load_income()



    def load_income(self):
        try:
            with open (json_file, "r") as file:
                payload = int(file.read())
                self.income = payload
                return self.income
            
        except FileNotFoundError:
            self.create_income_file()

            with open (json_file, "r") as file:
                payload = int(file.read())
                return payload
            


    def create_income_file(self):
        with open (json_file, "w") as file:
            json.dump(0,file)

    def add_to_income(self, credit):
        self.income += credit
        self.save_income()
        
        
    

    def remove_from_income(self,debit):
        self.income -= debit
        self.save_income()
        
        
    
    def save_income(self):
        with open(json_file, "w") as file:
            json.dump(self.income,file)


    def balance(self):
        return self.income



