class Employee:
    def salary_calculation(self):
        print("Salary of employees is calculated")

class Data_Analyst(Employee):
    def salary_calculation(self, salary):
        self.salary = salary
        return salary * 0.18 + salary

class Developeper:
    def salary_calculation(self, salary):
        self.salary = salary
        return salary * 0.25 + salary

e = Employee()
da = Data_Analyst()
d = Developeper()

e.salary_calculation()
print("Data Analyst salary after bonus:", da.salary_calculation(50000))
print("Developer salary after bonus:", d.salary_calculation(75000))

