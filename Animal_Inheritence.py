class Animal:
    def A_name(self):
        pass
    def No_legs(self):
        pass

class Dog(Animal):
    def __init__(self,name,legs):
        self.name=name
        self.legs=legs

    def A_name(self):
        return self.name

    def No_legs(self):
        return self.legs

name=input("Enter the name of the dog: ")
legs=int(input("Enter the number of legs of the dog: "))

dog=Dog(name,legs)
print(f"The name of the dog is {dog.A_name()} and it has {dog.No_legs()} legs")
