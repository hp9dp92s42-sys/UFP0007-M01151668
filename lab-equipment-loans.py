class Equipment:
    def __init__(self,equipment_id, equipment_name,availability, borrower_name):
        self.equipment_id = equipment_id
        self .equipment_name = equipment_name
        self.availability = availability
        self.borrower_name = borrower_name
        

    def loan(self, amount):
        if amount <= self.quantity:
            self.quantity -= amount
            return True
        else:
            return False

    def return_equipment(self, amount):
        self.quantity += amount