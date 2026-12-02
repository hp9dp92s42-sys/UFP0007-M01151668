# UFP0007-M01151668
## Lab Equipment Loans Management System

### Project Option

I chose the **Lab Equipment Loans** option for my UFP0007 Fundamentals of Computing and Software Development project.

### Project Description

The Lab Equipment Loans Management System is a Python-based application designed to simplify the management, borrowing and returning of laboratory equipment.

The system provides an interactive, menu-driven interface that allows users to manage different types of laboratory equipment efficiently while maintaining accurate borrowing and availability information.

### Main Features

- Display all registered laboratory equipment.
- Borrow equipment using a unique equipment ID.
- Return previously borrowed equipment.
- Check equipment availability and borrower information.
- Calculate late fees based on equipment type.
- Validate user inputs to prevent invalid operations.
- Manage laptops, microscopes and projectors.

### Object-Oriented Programming Concepts

The project implements the following OOP principles:

- **Encapsulation:** Private attributes, getter methods and validated setter methods are used to protect equipment data.
- **Inheritance:** The Laptop, Microscope and Projector classes inherit common attributes and methods from the Equipment parent class.
- **Polymorphism:** Each child class overrides the late fee calculation method to apply its own daily rate.
- **Abstraction:** Complex operations are organised into reusable methods and functions, providing a simplified user interface.

### Project File Structure

| File | Description |
|---|---|
| `main.py` | Main program and interactive menu |
| `lab_equipment_loans.py` | Parent Equipment class |
| `equipment_types.py` | Laptop, Microscope and Projector child classes |
| `equipment.csv` | Equipment data file |
| `class-diagram.png` | UML class diagram |
| `README.md` | Project documentation |

### How to Run the Program

1. Ensure Python is installed on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Enter `python main.py`.
5. Select an option from the interactive menu.

### Technologies Used

- Python
- Visual Studio Code
- Git and GitHub
- CSV
- UML Class Diagram

### Project Objective

The main objective of this project is to demonstrate the practical application of object-oriented programming principles through the development of a functional, organised and user-friendly laboratory equipment management system.