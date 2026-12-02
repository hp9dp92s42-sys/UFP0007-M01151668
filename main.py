
from equipment_types import Laptop, Microscope, Projector

# Create equipment objects
laptop = Laptop(1, "Dell Laptop", True, "", "Intel i5")
microscope = Microscope(2, "Microscope", True, "", "100x")
projector = Projector(3, "Epson Projector", True, "", 3000)

equipment_list = [laptop, microscope, projector]


# Find equipment using its ID
def find_equipment():
    equipment_id = input("Enter equipment ID: ")

    for equipment in equipment_list:
        if str(equipment.get_equipment_id()) == equipment_id:
            return equipment

    print("Invalid equipment ID.")
    return None


# Display all equipment
def display_equipment():
    print("\n--- EQUIPMENT LIST ---")

    for equipment in equipment_list:
        print(equipment.get_equipment_id(),
              equipment.get_equipment_name())


# Borrow equipment
def borrow_equipment():
    display_equipment()
    equipment = find_equipment()

    if equipment is not None:
        if equipment.get_availability():
            name = input("Enter borrower name: ").strip()

            if name == "":
                print("Name cannot be empty.")
            elif equipment.loan(name):
                print("Equipment borrowed successfully.")
        else:
            print("Equipment is already borrowed.")


