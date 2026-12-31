# Q5 Employee Salary

class Employee:
    def __init__(self, name, age, month_salary):
        self.name = name
        self.age = age
        self.month_salary = month_salary
        self.daily_salary = self.calculate_daily_salary()
        self.year_salary = self.calculate_year_salary()

    def calculate_daily_salary(self):
        return self.month_salary / 30

    def calculate_year_salary(self):
        return self.month_salary * 12

    def result(self):
        return (
            f"Employee Name: {self.name}\n"
            f"Employee Age: {self.age}\n"
            f"Monthly Salary: {self.month_salary}\n"
            f"Daily Salary: {self.daily_salary}\n"
            f"Yearly Salary: {self.year_salary}"
        )

emp1 = Employee("Syed Adil Ali", 23, 30000)
print(emp1.result())
