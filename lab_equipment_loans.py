from datetime import date, timedelta


class Equipment:
    def __init__(self, equipment_id, equipment_name,
                 availability, borrower_name, due_date=""):

        self.__equipment_id = equipment_id
        self.__equipment_name = equipment_name
        self.__availability = availability
        self.__borrower_name = borrower_name
        self.__due_date = due_date

    def get_equipment_id(self):
        return self.__equipment_id

    def get_equipment_name(self):
        return self.__equipment_name

    def get_availability(self):
        return self.__availability

    def get_borrower_name(self):
        return self.__borrower_name

    # Get the equipment return deadline
    def get_due_date(self):
        return self.__due_date

    def loan(self, borrower_name):
        if self.__availability == True:
            self.__availability = False
            self.__borrower_name = borrower_name

            # Equipment must be returned within 7 days
            self.__due_date = (
                date.today() + timedelta(days=7)
            ).isoformat()

            return True
        else:
            return False

    def return_equipment(self):
        if self.__availability == False:
            self.__availability = True
            self.__borrower_name = ""
            self.__due_date = ""
            return True
        else:
            return False

    def set_equipment_name(self, value):
        if value == "":
            return False

        self.__equipment_name = value
        return True

    # Set due date with validation
    def set_due_date(self, value):
        if value == "":
            self.__due_date = ""
            return True

        try:
            self.__due_date = date.fromisoformat(value).isoformat()
            return True
        except (ValueError, TypeError):
            return False

    # Check whether equipment is overdue
    def is_overdue(self):
        if self.__availability == False and self.__due_date != "":
            return date.today() > date.fromisoformat(self.__due_date)

        return False

    def calculate_late_fee(self, days):
        if days < 0:
            return 0

        return days * 50