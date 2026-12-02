
from equipment_types import Laptop, Microscope, Projector

# Create equipment objects
laptop = Laptop(1, "Dell Laptop", True, "", "Intel i5")
microscope = Microscope(2, "Microscope", True, "", "100x")
projector = Projector(3, "Epson Projector", True, "", 3000)

# Test borrowing equipment
print(laptop.loan("John"))
print(laptop.get_borrower_name())
print(laptop.get_availability())

# Test late fees
print(laptop.calculate_late_fee(2))
print(microscope.calculate_late_fee(2))
print(projector.calculate_late_fee(2))

# Test returning equipment
print(laptop.return_equipment())
print(laptop.get_availability())
