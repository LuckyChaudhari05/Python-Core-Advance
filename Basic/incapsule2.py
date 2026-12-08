class Student:

    def __init__(self):
        self.name = "Lucky"       
        self._age = 21            
        self.__marks = 90         


s1 = Student()

print(s1.name)
print(s1._age)

