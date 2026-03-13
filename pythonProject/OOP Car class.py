#OOP Method

class car:
    def __init__(self,brand,module,color):
        self.brand = brand
        self.module = module
        self.color = color

    def carInfo(self):
        return  "Brand: {},Module: {},Color: {}".format(self.brand,self.module,self.color)

car_1 = car("Audi","R8","Black")
print(car_1.carInfo())