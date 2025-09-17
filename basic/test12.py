class Student:

    company = 'SXT'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        return f"Name: {self.name}, Age: {self.age}"

    @classmethod
    def PrintClassName(cls):
        return cls.company

    @staticmethod
    def PrintStatic():
        print( "This is a static method")


Student.PrintStatic()