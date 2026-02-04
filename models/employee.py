class Employee:
    def __init__(self, name, emp_id, base_salary):
        self.name = name
        self.emp_id = emp_id
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary
    
    def display_details(self):
        print(f"\nName : {self.name}")
        print(f"Emp_id : {self.emp_id}")
        print(f"Base Salary : {self.base_salary}")
        print(f"Total Salary : {self.calculate_salary()}")
        print("-------------------------")
    