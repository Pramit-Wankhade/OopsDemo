class Employee:
    def __init__(self,e_id,e_name,e_dept):
        self.e_id = e_id
        self.e_name = e_name
        self.e_dept = e_dept

    def display(self):
        print("Employee ID:", self.e_id)
        print("Employee Name:", self.e_name)
        print("Employee Department:", self.e_dept)
        print()


class EmployeeManagementSystem:
    def __init__(self):
        self.employeelist = []

    def add_employee(self, e_id, e_name, e_dept):
        employee = Employee(e_id, e_name, e_dept)
        self.employeelist.append(employee)
        print("Employee added successfully!")

    def display_employees(self):
        if not self.employeelist:
            print("No employee record found")
            return

        for employee in self.employeelist:
            employee.display()

    def find_employee(self, e_id):
        for employee in self.employeelist:
            if employee.e_id == e_id:
                return employee

        return None

    def delete_employee(self, e_id):
        for employee in self.employeelist:
            if employee.e_id == e_id:
                self.employeelist.remove(employee)
                print("Employee deleted successfully!")
                return

        print("Employee not found!")

def main():
    system = EmployeeManagementSystem()
    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            e_id = input("Enter Employee ID: ")
            e_name = input("Enter Employee Name: ")
            e_dept = input("Enter Employee Department: ")
            system.add_employee(e_id, e_name, e_dept)

        elif choice == 2:
            e_id = input("Enter Employee ID to find: ")
            employee = system.find_employee(e_id)
            if employee:
                employee.display()
            else:
                print("Employee not found.")

        elif choice == 3:
            e_id = input("Enter Employee ID to delete: ")
            system.delete_employee(e_id)

        elif choice == 4:
            system.display_employees()

        elif choice == 5:
            print("Exiting the program.")
            break

        else:
            print("Invalid choice!")
            

if __name__ == "__main__":
    main()



