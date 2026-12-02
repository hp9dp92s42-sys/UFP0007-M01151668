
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


# Return equipment
def return_equipment():
    display_equipment()
    equipment = find_equipment()

    if equipment is not None:
        if equipment.return_equipment():
            print("Equipment returned successfully.")
        else:
            print("Equipment is not currently borrowed.")


# Check availability
def check_availability():
    print("\n--- EQUIPMENT AVAILABILITY ---")

    for equipment in equipment_list:
        if equipment.get_availability():
            print(equipment.get_equipment_name(),
                  "- Available")
        else:
            print(equipment.get_equipment_name(),
                  "- Borrowed by",
                  equipment.get_borrower_name())


# Calculate late fee
def calculate_fee():
    display_equipment()
    equipment = find_equipment()

    if equipment is not None:
        try:
            days = int(input("Enter number of days late: "))

            if days < 0:
                print("Days cannot be negative.")
            else:
                fee = equipment.calculate_late_fee(days)
                print(f"Late fee: Rs {fee:.2f}")

        except ValueError:
            print("Please enter a valid number.")


# Main menu
while True:
    print("\n================================")
    print("     LAB EQUIPMENT LOANS")
    print("================================")
    print("1. Display all equipment")
    print("2. Borrow equipment")
    print("3. Return equipment")
    print("4. Check availability")
    print("5. Calculate late fee")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        display_equipment()

    elif choice == "2":
        borrow_equipment()

    elif choice == "3":
        return_equipment()

    elif choice == "4":
        check_availability()

    elif choice == "5":
        calculate_fee()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Please try again.")

    input("\nPress Enter to continue...")
