class Employee:
    def __init__(self, employee_id, name, age, department, salary, experience):
        self.employee_id = employee_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary
        self.experience = experience

    def display_details(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Department:", self.department)
        print("Salary:", self.salary)
        print("Experience:", self.experience, "years")
