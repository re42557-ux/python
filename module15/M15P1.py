
class Employee:
    def __init__(self, name, salary):
        self.name =name
        self.salary =salary
    def bonus(self, rate):
        return self.salary*rate
class Manager(Employee):
    def long_term_bonus(self):
        return self.salary*.40


emp1 = Employee("John Smith", 50000)
emp2 = Employee("Mary Johnson", 60000)

man1 = Manager("Bob Brown", 80000)
man2 = Manager("Susan White", 90000)

print("Employee information")
print("Employee:", emp1.name)
print("Salary: $",emp1.salary)
print()
print("Employee information")
print("Employee:", emp2.name)
print("Salary: $", emp2.salary)
print()
print("Manager information")
print("Manager:", man1.name)
print("Salary: $", man1.salary)
print("Long Term Bonus: $", man1.long_term_bonus())
print()
print("Manager information")
print("Manager:", man2.name)
print("Salary: $", man2.salary)
print("Long Term Bonus: $", man2.long_term_bonus())
