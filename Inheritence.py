import math

class shape: # Parent class
    def calc_area(self):
        pass
    def calc_perimeter(self):
        pass

class circle(shape): # Child class
    def __init__(self,radius):
        self.radius=radius

    def calc_area(self):
        return math.pi*self.radius*self.radius

    def calc_perimeter(self):
        return 2*math.pi*self.radius


r=int(input("Enter radius of circle: "))

cal=circle(r)
print("Perimeter of circle = ",cal.calc_perimeter())
print("Area of circle = ",cal.calc_area())