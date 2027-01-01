
class Employee:

    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display(self):
        print("\n--- Employee Details ---")
        print("Employee Name:", self.name)
        print("Employee ID:", self.emp_id)
        print("Salary:", self.salary)

    def update_salary(self, new_salary):
        self.salary = new_salary
        print("Salary Updated Successfully!")


# Creating objects
emp1 = Employee("Sanjana", 101, 25000)
emp2 = Employee("Rahul", 102, 30000)

# Calling methods
emp1.display()
emp1.update_salary(35000)
emp1.display()

emp2.display()
