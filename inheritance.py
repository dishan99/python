#inheritance-> process of sharing properties of parent class to its child class

class Person:
    def person_info(self,name,address):
        print("student name is ",name,"he lives in",address)

class Company:
    def company_info(self,name,address):
        print("Company name is",name,"Company is located at",address)
class Employee(Person,Company):
    def employee_info(self,skill,salary):
        print("Employee skills are",skill,"his monthly income is",salary)

class Employee_background(Employee):
    def employee_background(self,education,experience):
        super().person_info("Draken",'kathmandu')
        print('education level upto',education,"Experience upto", experience)

emp = Employee_background()
emp.employee_background("Master","5 years")

emp.employee_info("Python",150000)

emp.company_info("Dursikshya","Jamal")
