class Person:
    def __init__(self, name , idnumber):
        self.name= name
        self.idnumber = idnumber
    def print_details(self):
        print(self.name)
        print(self.idnumber)

class Employee(Person):
    def __init__(self, name, idnumber, salary , post):
        self.salary = salary
        self.post = post
        Person.__init__(self, name, idnumber)
o1 = Employee("Maahir",613790,"1**-10","overlord" )
o1.print_details()