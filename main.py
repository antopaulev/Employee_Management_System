from models.employee import Employee
from models.developer import Developer
from models.manager import Manager

employees = []

while True:

    print("\n===Employee Managemnt System===")
    print("\n1.Add Developer")
    print("2.Add Manager")
    print("3.Show all Employee Details")
    print("4.Exit")

    choice = int(input("\nChoose any option: "))

    if choice == 1:
        name = input("\nEnter your name: ")
        emp_id = input("Enter your employee_id: ")
        base_salary = int(input("Enter your base salary: "))
        bonus = int(input("Enter your bonus amount: "))
        dev = Developer(name, emp_id, base_salary, bonus)
        employees.append(dev)

    
    elif choice == 2:
        name = input("\nEnter your name: ")
        emp_id = input("Enter your employee_id: ")
        base_salary = int(input("Enter your base salary: "))
        allowance = int(input("Enter your allowance amount: "))
        manager = Manager(name, emp_id, base_salary, allowance)
        employees.append(manager)


    elif choice == 3:
        if not employees:
            print("\nNo employees have been added yet.")
        else:
            for emp in employees:
                emp.display_details()

    elif choice == 4:
        print("\nExiting the Program.....")
        break

    else:
        print("\nInvalid Choice !!.Please Enter diffrent Choice.")