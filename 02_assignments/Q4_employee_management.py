# Q4 Employee Management

class EmployeeManagement:
    def __init__(self, name, experience, salary):
        self.name = name
        self.experience = experience
        self.salary = salary
        self.bonus = self.calculate_bonus()
        self.total_salary = self.calculate_total_salary()

    def calculate_bonus(self):
        return self.salary * 0.10

    def calculate_total_salary(self):
        return self.salary + self.bonus

    def result(self):
        return (
            f"Employee Name: {self.name}\n"
            f"Experience: {self.experience}\n"
            f"Salary: {self.salary}\n"
            f"Bonus: {self.bonus}\n"
            f"Total Salary: {self.total_salary}"
        )

emp1 = EmployeeManagement("Syed Adil Ali", 1, 300000)
emp2 = EmployeeManagement("Adil", 0, 25000)

print(emp1.result())
print("------------------")
print(emp2.result())
