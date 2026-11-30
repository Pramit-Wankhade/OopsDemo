# class person:
#    dept="Comp"

#    def __init__(self, name, age):
#         self.name = name
#         self.age = age

#    def getAge(self):
#        return self.age

# p1=person("Pramit",20)
# p_name=p1.name
# p_age=p1.age
# p_age=p1.getAge()
# p_dept=p1.dept

# print(p1.name)
# print(p1.age)

# print("Name = ",p_name)
# print("Age = ",p_age)
# print("Dept = ",p_dept)


class circle:

    def __init__(self, radius):
        self.radius = radius

    def Area(self):
        return 3.14 * self.radius * self.radius

    def Circumference(self):
        return 2*3.14*self.radius


radius = int(input("Enter Radius:"))


print("Area = ", circle(radius).Area())
print("Circumference = ",circle(radius).Circumference())
