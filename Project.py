class Employee:
    # Constructor
    def __init__(self, name, emp_id, salary):
        self.name = name          # public
        self.emp_id = emp_id      # public
        self.__salary = salary    # private

    # Method to get salary
    def get_salary(self):
        return self.__salary

    # Method to increment salary
    def increment_salary(self, amount):
        if amount > 0:
            self.__salary += amount
            print("Salary increased successfully.")
        else:
            print("Invalid amount.")

    # Method to display employee details
    def display_employee(self):
        print("\nEmployee Details")
        print("Name:", self.name)
        print("Employee ID:", self.emp_id)


# -------- Main Program --------
print("Employee Salary Management System")

name = input("Enter employee name: ")
emp_id = input("Enter employee ID: ")
salary = float(input("Enter initial salary: "))

# Create Employee object
emp = Employee(name, emp_id, salary)

while True:
    print("\nMenu")
    print("1. View employee info")
    print("2. View salary")
    print("3. Increment salary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        emp.display_employee()

    elif choice == "2":
        print("Salary:", emp.get_salary())

    elif choice == "3":
        amount = float(input("Enter amount to increase salary: "))
        emp.increment_salary(amount)

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Try again.")
