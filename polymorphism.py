# polymorphism means different form of method

text = "Hello dursikshya student"
number_student = [1,2,3,4,5]

print(len(text))
print(len(number_student))

class Vehicle:
    def vehicle_info(self,name,brand):
        print("vehicle name is ",name,"brand name is ",brand)

    def max_speed(self):
        print("average speed of all vehicle is 220km/hr")

class Motorbike(Vehicle):
    def max_speed(self):
        print("Average speed of mototcycle is 150km/hr")
class Car(Vehicle):
    def max_speed(self):
        print("Average speed of car is 250km/hr")
vehicle = Vehicle()
moto = Motorbike()
car = Car()
vehicle.max_speed()
moto.vehicle_info("Bullet","Royal Enfield")
moto.max_speed()
car.max_speed()