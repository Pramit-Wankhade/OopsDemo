class vehicle:
    def vehicle(self):
        print("In parent class vehicle")


class car(vehicle):
    def car_info(self):
        print("First child")


class sportscar(car):
    def sportscar_info(self):
        print("Second child")


s1 = sportscar()
s1.vehicle()
s1.car_info()
s1.sportscar_info()


class father:
    def father_info(self):
        print("In parent class father")


class mother(father):
    def mother_info(self):
        print("In child class mother")


class son(mother):
    def son_info(self):
        print("In child class son")


s2 = son()
s2.father_info()
s2.mother_info()
s2.son_info()
