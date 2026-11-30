class circle:

    def __init__(self, radius):
        self.radius = radius

    def Area(self):
        return 3.14 * self.radius * self.radius

    def Circumference(self):
        return 2*3.14*self.radius


radius = int(input("Enter Radius:"))

c1=circle(radius)
print("Area = ",c1.Area())
print("Circumference = ",c1.Circumference())

print("Area = ", circle(radius).Area())
print("Circumference = ",circle(radius).Circumference())