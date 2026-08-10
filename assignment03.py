#1
class printer():
    def prints(self):
        print('printing')
class scanner():
    def scan(self):
        print('scanning')
class machine(printer,scanner):
    pass

obj=machine()
obj.prints()
obj.scan()

#2
class OnlinePayment:
    def online_payment(self):
        print("Online payment successful.")

class CashPayment:
    def cash_payment(self):
        print("Cash payment successful.")

class Billing(OnlinePayment, CashPayment):
    def display(self):
        print("Billing Module")

bill = Billing()
bill.display()
bill.online_payment()
bill.cash_payment()

#3
class Calling:
    def make_call(self):
        print("Calling...")

class Camera:
    def take_photo(self):
        print("Photo captured.")

class Smartphone(Calling, Camera):
    def display(self):
        print("Smartphone Features")

phone = Smartphone()
phone.display()
phone.make_call()
phone.take_photo()

#4
class PersonalInfo:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_personal(self):
        print("Name:", self.name)
        print("Age:", self.age)

class JobInfo:
    def __init__(self, employee_id, department):
        self.employee_id = employee_id
        self.department = department

    def display_job(self):
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Employee(PersonalInfo, JobInfo):
    def __init__(self, name, age, employee_id, department):
        PersonalInfo.__init__(self, name, age)
        JobInfo.__init__(self, employee_id, department)

    def display(self):
        self.display_personal()
        self.display_job()

emp = Employee("Anu", 20, 101, "HR")
emp.display()

#5
class Logging:
    def log(self):
        print("Logging enabled.")

class Database:
    def connect(self):
        print("Database connected.")

class Application(Logging, Database):
    def display(self):
        print("Application Started")

app = Application()
app.display()
app.log()
app.connect()

#6
class AcademicDetails:
    def __init__(self, roll_number, course):
        self.roll_number = roll_number
        self.course = course

    def display_academic(self):
        print("Roll Number:", self.roll_number)
        print("Course:", self.course)

class PersonalDetails:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_personal(self):
        print("Name:", self.name)
        print("Age:", self.age)

class StudentProfile(AcademicDetails, PersonalDetails):
    def __init__(self, roll_number, course, name, age):
        AcademicDetails.__init__(self, roll_number, course)
        PersonalDetails.__init__(self, name, age)

    def display(self):
        self.display_academic()
        self.display_personal()

student = StudentProfile("S101", "B.Tech CSE", "Anu", 20)
student.display()

#7
class Engine:
    def __init__(self, engine_type):
        self.engine_type = engine_type

    def display_engine(self):
        print("Engine Type:", self.engine_type)

class Safety:
    def __init__(self, airbags):
        self.airbags = airbags

    def display_safety(self):
        print("Airbags:", self.airbags)

class Car(Engine, Safety):
    def __init__(self, engine_type, airbags):
        Engine.__init__(self, engine_type)
        Safety.__init__(self, airbags)

    def display(self):
        self.display_engine()
        self.display_safety()

car = Car("Petrol", 6)
car.display()