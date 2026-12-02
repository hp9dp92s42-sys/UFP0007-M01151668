class Equipment:
    def __init__(self,equipment_id, equipment_name,availability, borrower_name):
        self.__equipment_id = equipment_id
        self.__equipment_name = equipment_name
        self.__availability = availability
        self.__borrower_name = borrower_name

    def get_equipment_id(self):
        return self.__equipment_id

    def get_equipment_name(self):
        return self.__equipment_name

    def get_availability(self):
        return self.__availability

    def get_borrower_name(self):
        return self.__borrower_name 

    def loan(self, borrower_name):
        if self.availability == True:
            self.availability = False
            self.borrower_name = borrower_name
            return True
        else:
            return False

        