from models.employee import Employee

class Manager(Employee):
    def __init__(self, name, emp_id, base_salary, allowance):
        super().__init__(name, emp_id, base_salary)
        self.allowance = allowance

    def calculate_salary(self):
        return self.base_salary + self.allowance
    
    def display_details(self):
        super().display_details()
     