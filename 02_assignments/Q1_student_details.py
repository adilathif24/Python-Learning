# Q1 Student Details

class StudentDetails:
    def __init__(self, name, roll, marks, status):
        self.name = name
        self.roll = roll
        self.marks = marks
        self.status = status

    def student(self):
        return (
            f"Name: {self.name}\n"
            f"Roll: {self.roll}\n"
            f"Marks: {self.marks}\n"
            f"Status: {self.status}"
        )

s1 = StudentDetails("Syed Adil Ali", 53, 90, True)
print(s1.student())
