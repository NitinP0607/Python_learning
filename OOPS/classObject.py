"""A class is a blueprint or template used to create objects.
A class defines:

   1.Attributes: Variables that store data.
   2.Methods: Functions that define behavior. """

class Person:
    name = "Nitin"
    occupation = "Software Engineer"
    networth = 1000000
    def info(self):
        print(f"Name: {self.name}")
        print(f"Occupation: {self.occupation}")
        print(f"Net Worth: {self.networth}")

'''
An object is an instance of a class.
In simple words:
    Class = Blueprint
    Object = Actual thing created using that blueprint
'''

a= Person()
b=Person()
c=Person()


a.name = "Manish"
a.occupation = "Data Scientist"
a.networth= 2000000

b.name = "Rohit"
b.networth= 1500000


c.name = "Ankit"
c.occupation = "Product Manager"


a.info()
b.info()
c.info()




# Another Practical example

'''class Employee:

    company = "Microsoft"

    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    def info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Department: {self.department}")
        print(f"Company: {self.company}")

    def increase_salary(self, amount):
        self.salary += amount


emp1 = Employee("Nitin", 50000, "IT")

emp1.info()

print("After Salary Increment:")

emp1.increase_salary(10000)

emp1.info()'''