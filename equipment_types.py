from lab_equipment_loans import Equipment

class Laptop(Equipment):
    def __init__(self, equipment_id, equipment_name, availability, borrower_name, processor):
        super().__init__(equipment_id, equipment_name, availability, borrower_name)
        self.__processor = processor

    def get_processor(self):
        return self.__processor

    def calculate_late_fee(self, days):
        return super().calculate_late_fee(days) * 2


class Microscope(Equipment):
    def __init__(self, equipment_id, equipment_name, availability, borrower_name, magnification):
        super().__init__(equipment_id, equipment_name, availability, borrower_name)
        self.__magnification = magnification

    def get_magnification(self):
        return self.__magnification

    def calculate_late_fee(self, days):
        return super().calculate_late_fee(days) * 3


class Projector(Equipment):
    def __init__(self, equipment_id, equipment_name, availability, borrower_name, brightness):
        super().__init__(equipment_id, equipment_name, availability, borrower_name)
        self.__brightness = brightness

    def get_brightness(self):
        return self.__brightness

    def calculate_late_fee(self, days):
        return super().calculate_late_fee(days) * 1.5