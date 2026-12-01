class vehicle:
    def vehicle_info(self):
        print("Inside Vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside Car class")

class truck(vehicle):
    def truck_info(self):
        print("Inside Truck class")

class sportscar(car,truck,vehicle,):
    def sportscar_info(self):
        print("Inside Sportscar class")

s1 = sportscar()
s1.vehicle_info()
s1.car_info()
s1.truck_info()
s1.sportscar_info()