#1
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)

class Student(Person):

    def __init__(self, name, age, roll_number, marks):
        super().__init__(name, age)
        self.roll_number = roll_number
        self.marks = marks

    def display_student(self):
        self.display_person()
        print("Roll Number:", self.roll_number)
        print("Marks:", self.marks)

class Result(Student):

    def display_result(self):
        self.display_student()
        print("Result: Pass")

student1 = Result("Anu", 20, "S101", 89)
student1.display_result()

2
class Animal:

    def eat(self):
        print("Animal is eating.")

class Dog(Animal):

    def bark(self):
        print("Dog is barking.")

class Puppy(Dog):

    def play(self):
        print("Puppy is playing.")

puppy1 = Puppy()
puppy1.eat()
puppy1.bark()
puppy1.play()

#3
class Company:

    def __init__(self, company_name):
        self.company_name = company_name

    def display_company(self):
        print("Company Name:", self.company_name)

class Employee(Company):

    def __init__(self, company_name, employee_id, employee_name):
        super().__init__(company_name)
        self.employee_id = employee_id
        self.employee_name = employee_name

    def display_employee(self):
        self.display_company()
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.employee_name)

class Salary(Employee):

    def __init__(self, company_name, employee_id, employee_name, salary):
        super().__init__(company_name, employee_id, employee_name)
        self.salary = salary

    def display_salary(self):
        self.display_employee()
        print("Salary:", self.salary)

emp1 = Salary("ABC", 101, "Rahul", 50000)
emp1.display_salary()