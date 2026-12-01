class vehicle:
    def info(self):
        print("This is vehicle")

class car(vehicle):
    def car_info(self,name):
        print("Car name is ",name)

class truck(vehicle):
    def truck_info(self,name):
        print("Truck name is ",name)

obj1=car()
obj1.info()
obj1.car_info("BMW")

obj2=truck()
obj2.info()
obj2.truck_info("Ford")