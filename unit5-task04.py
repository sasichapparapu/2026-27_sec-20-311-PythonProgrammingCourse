class Student:
    def __init__(self):
        self.name = "Sasi"     
        self._age = 17           
        self.__marks = 90       

    def display(self):
        print("Name:", self.name)
        print("Age:", self._age)
        print("Marks:", self.__marks)


s1 = Student()

s1.display()