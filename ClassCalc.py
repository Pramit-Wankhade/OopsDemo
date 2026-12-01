class calculator:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2  

    def addition(self):
            return self.num1+self.num2

    def subtraction(self):
            return self.num1-self.num2

    def multiplication(self):
            return self.num1*self.num2

    def division(self):
            if self.num2==0:
                return "Division by zero is not allowed"
            else:
                return self.num1/self.num2

a=int(input("Enter the first number: "))
b=int(input("Enter the second number: "))
c1=calculator(a,b)


print("Addition: ",c1.addition())
print("Subtraction: ",c1.subtraction())
print("Multiplication: ",c1.multiplication())
print("Division: ",c1.division())
