class Dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed

    def GetDogInfo(self):
        print(f"The Dog's name is {self.name} and it's breed is {self.breed}")


dog_1 = Dog("Muffin","Shih tzu")
dog_1.GetDogInfo()      

dog_2 = Dog("Blake","German Shepherd")
dog_2.GetDogInfo()      


dog_3 = Dog("Rocky","Corgi")
dog_3.GetDogInfo()      


dog_4 = Dog("Entertainment","Golde Retriever")
dog_4.GetDogInfo()      


dog_5 = Dog("Jack","Dascshund")
dog_5.GetDogInfo()      


    


class Car:
    def __init__(self,name,brand,color,year):
        self.name=name
        self.brand=brand
        self.color=color
        self.year=year

    def GetInfo(self):

        print(f"Your name is {self.name} and your car is of brand {self.brand}, it was manufactured in {self.year} and it's color is {self.color}" )


        if self.year <=2000:
            print("Your Car is nor more under maintainable condition. It needs to go to the scrap yard")
        else:
            print("Your car is in perfect condition")


car_1 = Car("Pramit","Tata","Navy Blue",2000)
car_1.GetInfo()

car_2 = Car("Prathamesh","Mahindra","White",2005)
car_2.GetInfo()