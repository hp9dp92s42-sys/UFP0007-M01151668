import csv
from equipment_types import Laptop, Microscope, Projector

CSV_FILE = "equipment.csv"

# Create equipment objects
laptop = Laptop(1, "Dell Laptop", True, "", "Intel i5")
microscope = Microscope(2, "Microscope", True, "", "100x")
projector = Projector(3, "Epson Projector", True, "", 3000)

equipment_list = [laptop, microscope, projector]


# Save equipment to CSV
def save_equipment():
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "equipment_id",
            "equipment_name",
            "equipment_type",
            "availability",
            "borrower_name",
            "late_fee_per_day",
            "specification",
            "due_date"
        ])

        for equipment in equipment_list:

            if isinstance(equipment, Laptop):
                specification = equipment.get_processor()

            elif isinstance(equipment, Microscope):
                specification = equipment.get_magnification()

            elif isinstance(equipment, Projector):
                specification = equipment.get_brightness()

            writer.writerow([
                equipment.get_equipment_id(),
                equipment.get_equipment_name(),
                type(equipment).__name__,
                equipment.get_availability(),
                equipment.get_borrower_name(),
                equipment.calculate_late_fee(1),
                specification,
                equipment.get_due_date()
            ])

    print("Equipment records saved.")


# Load equipment from CSV
def load_equipment():
    records = []

    try:
        with open(CSV_FILE, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                equipment_id = int(row["equipment_id"])
                name = row["equipment_name"]
                availability = row["availability"] == "True"
                borrower = row["borrower_name"]
                specification = row["specification"]
                due_date = row.get("due_date", "")

                if row["equipment_type"] == "Laptop":
                    equipment = Laptop(
                        equipment_id, name, availability,
                        borrower, specification
                    )

                elif row["equipment_type"] == "Microscope":
                    equipment = Microscope(
                        equipment_id, name, availability,
                        borrower, specification
                    )

                elif row["equipment_type"] == "Projector":
                    equipment = Projector(
                        equipment_id, name, availability,
                        borrower, int(specification)
                    )

                else:
                    continue

                equipment.set_due_date(due_date)
                records.append(equipment)

        return records

    except FileNotFoundError:
        return equipment_list


equipment_list = load_equipment()


# Find equipment using its ID
def find_equipment():
    equipment_id = input("Enter equipment ID: ").strip()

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
                print("Due date:", equipment.get_due_date())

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
                  equipment.get_borrower_name(),
                  "- Due date:",
                  equipment.get_due_date())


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


# Add new equipment
def add_equipment():
    print("\n--- ADD EQUIPMENT ---")

    try:
        equipment_id = int(input("Enter new equipment ID: "))

        if equipment_id <= 0:
            print("ID must be positive.")
            return

        for equipment in equipment_list:
            if equipment.get_equipment_id() == equipment_id:
                print("Equipment ID already exists.")
                return

        name = input("Enter equipment name: ").strip()

        if name == "":
            print("Equipment name cannot be empty.")
            return

        print("1. Laptop")
        print("2. Microscope")
        print("3. Projector")

        equipment_type = input("Select equipment type: ")

        if equipment_type == "1":
            processor = input("Enter processor: ").strip()

            if not processor:
                print("Processor cannot be empty.")
                return

            equipment = Laptop(
                equipment_id, name, True, "", processor
            )

        elif equipment_type == "2":
            magnification = input("Enter magnification: ").strip()

            if not magnification:
                print("Magnification cannot be empty.")
                return

            equipment = Microscope(
                equipment_id, name, True, "", magnification
            )

        elif equipment_type == "3":
            brightness = int(input("Enter brightness: "))

            if brightness <= 0:
                print("Brightness must be positive.")
                return

            equipment = Projector(
                equipment_id, name, True, "", brightness
            )

        else:
            print("Invalid equipment type.")
            return

        equipment_list.append(equipment)
        print("Equipment added successfully.")

    except ValueError:
        print("Please enter a valid number.")


# Update equipment details
def update_equipment():
    display_equipment()
    equipment = find_equipment()

    if equipment is not None:
        new_name = input("Enter new equipment name: ").strip()

        if equipment.set_equipment_name(new_name):
            print("Equipment updated successfully.")
        else:
            print("Invalid equipment name.")


# Search equipment
def search_equipment():
    equipment = find_equipment()

    if equipment is not None:
        print("\n--- EQUIPMENT DETAILS ---")
        print("ID:", equipment.get_equipment_id())
        print("Name:", equipment.get_equipment_name())
        print("Type:", type(equipment).__name__)
        print("Available:", equipment.get_availability())
        print("Borrower:", equipment.get_borrower_name())
        print("Due date:", equipment.get_due_date())
        print("Daily late fee:",
              equipment.calculate_late_fee(1))


# Display overdue loans
def display_overdue():
    print("\n--- OVERDUE LOANS ---")

    found = False

    for equipment in equipment_list:
        if equipment.is_overdue():
            print("Equipment:", equipment.get_equipment_name())
            print("Borrower:", equipment.get_borrower_name())
            print("Due date:", equipment.get_due_date())
            print("----------------------------")

            found = True

    if not found:
        print("No overdue loans found.")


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
    print("6. Add new equipment")
    print("7. Update equipment details")
    print("8. Search equipment")
    print("9. Display overdue loans")
    print("0. Save and exit")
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
        add_equipment()

    elif choice == "7":
        update_equipment()

    elif choice == "8":
        search_equipment()

    elif choice == "9":
        display_overdue()

    elif choice == "0":
        save_equipment()
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice. Please try again.")

    input("\nPress Enter to continue...")