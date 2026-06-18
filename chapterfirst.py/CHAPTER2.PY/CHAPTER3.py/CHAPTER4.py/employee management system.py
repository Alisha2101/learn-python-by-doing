class Employees:
    def __init__(self):
        self.employee = {}

    def addemployee(self):
        emp_id = int(input("Enter employee id: "))
        if emp_id in self.employee:
            print("Employee id already exists.")
            return

        name = input("Enter employee name: ")
        salary = int(input("Enter employee salary: "))
        self.employee[emp_id] = {
            "name": name,
            "salary": salary,
        }
        print("Added successfully.")

    def displayemployees(self):
        if not self.employee:
            print("No employees found.")
            return

        print("\nEmployee list:")
        for emp_id, details in self.employee.items():
            print(f"ID: {emp_id}, Name: {details['name']}, Salary: {details['salary']}")

    def searchemployee(self):
        emp_id = int(input("Enter employee id: "))
        if emp_id in self.employee:
            details = self.employee[emp_id]
            print("Employee details found:")
            print(f"ID: {emp_id}, Name: {details['name']}, Salary: {details['salary']}")
        else:
            print("No details found.")

    def updatesalary(self):
        emp_id = int(input("Enter employee id: "))
        if emp_id not in self.employee:
            print("Employee not found.")
            return

        newsalary = int(input("Enter new salary: "))
        self.employee[emp_id]["salary"] = newsalary
        print("Salary updated successfully.")

    def deleteemployee(self):
        emp_id = int(input("Enter employee id: "))
        if emp_id in self.employee:
            del self.employee[emp_id]
            print("Deleted successfully.")
        else:
            print("Employee not found.")


obj = Employees()

while True:
    print("\n----employee management system----\n")
    print("1 - Add employee")
    print("2 - Display all employees")
    print("3 - Search employee")
    print("4 - Update salary")
    print("5 - Delete employee")
    print("6 - Exit")

    try:
        choice = int(input("Enter the choice: "))
    except ValueError:
        print("Invalid choice. Enter a number between 1 and 6.")
        continue

    if choice == 1:
        obj.addemployee()
    elif choice == 2:
        obj.displayemployees()
    elif choice == 3:
        obj.searchemployee()
    elif choice == 4:
        obj.updatesalary()
    elif choice == 5:
        obj.deleteemployee()
    elif choice == 6:
        print("Exiting program.")
        break
    else:
        print("Wrong choice entered!")


        