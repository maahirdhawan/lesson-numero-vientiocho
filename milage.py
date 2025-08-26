class vehicle: #PARENT
    def __init__(self,max_speed,mileage,name):
        self.max_speed = max_speed
        self.mileage = mileage
        self.name = name

class Bus(vehicle): #CHILD
    pass
o1 = Bus(134,4,"Volwao buus")
print(o1.max_speed)
print(o1.mileage)
print(o1.name)