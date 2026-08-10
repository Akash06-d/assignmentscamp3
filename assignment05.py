#1
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def display_person(self):
        print("\nName:", self.name)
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
        print()

name=input('enter name: ')
age=int(input('enter age: '))
roll_number=input('enter roll number: ')
marks=int(input('enter the marks'))
student1 = Student(name,age,roll_number,marks)
student1.display_student()

#2
class Employee:

    def __init__(self, employee_id, employee_name):
        self.employee_id = employee_id
        self.employee_name = employee_name

    def display_employee(self):
        print("Employee ID:", self.employee_id)
        print("Employee Name:", self.employee_name)

class Manager(Employee):

    def __init__(self, employee_id, employee_name, department):
        super().__init__(employee_id, employee_name)
        self.department = department

    def display_manager(self):
        self.display_employee()
        print("Department:", self.department)

manager1 = Manager(101, "Rahul", "Human Resources")
manager1.display_manager()

#3
class Vehicle:

    def start(self):
        print("Vehicle has started.")

class Car(Vehicle):

    def drive(self):
        print("Car is driving.")

car1 = Car()
car1.start()
car1.drive()

#4
class Account:

    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def display_account(self):
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

class SavingsAccount(Account):

    def __init__(self, account_number, balance, interest_rate):
        super().__init__(account_number, balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = (self.balance * self.interest_rate) / 100
        print("Interest:", interest)

account1 = SavingsAccount(1001, 50000, 5)
account1.display_account()
account1.calculate_interest()

#5
class Member:

    def __init__(self, member_id, member_name):
        self.member_id = member_id
        self.member_name = member_name

    def display_member(self):
        print("Member ID:", self.member_id)
        print("Member Name:", self.member_name)

class LibraryMember(Member):

    def __init__(self, member_id, member_name, books_issued):
        super().__init__(member_id, member_name)
        self.books_issued = books_issued

    def display_library_member(self):
        self.display_member()
        print("Books Issued:", self.books_issued)

member1 = LibraryMember(101, "Anu", 3)
member1.display_library_member()