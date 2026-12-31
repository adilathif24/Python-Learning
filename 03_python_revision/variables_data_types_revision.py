# Python Revision - Variables and Data Types

name = "Adil"
age = 23
salary = 30000.50
is_active = True

print(type(name))
print(type(age))
print(type(salary))
print(type(is_active))

skills = ["Python", "Java", "SQL"]
coordinates = (10, 20)
numbers = {1, 2, 3}
employee = {"name": "Adil", "salary": 30000}

print(type(skills))
print(type(coordinates))
print(type(numbers))
print(type(employee))

number = "100"
print(int(number))

price = 100
print(float(price))

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)

emp = Employee("Adil", 30000)
emp.display()
