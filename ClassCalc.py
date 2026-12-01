class calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2  

    def add(self):
            return self.num1+self.num2

    def subtract(self):
            return self.num1-self.num2

    def multiply(self):
            return self.num1*self.num2

    def divide(self):
            if self.num2==0:
                return "Division by zero is not allowed"
            else:
                return self.num1/self.num2

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c1=calculator(a,b)


print("Addition: ",c1.add())
print("Subtraction: ",c1.subtract())
print("Multiplication: ",c1.multiply())
print("Division: ",c1.divide())
