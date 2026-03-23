import random
class Car:
    def __init__(self, registration_number, maximum_speed, current_speed=0, traveled_distance=0):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = current_speed
        self.traveled_distance = traveled_distance

    def accelerate(self, new_speed):
        self.current_speed= self.current_speed+ new_speed

        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

    def drive(self, n_hours):
        self.traveled_distance = self.traveled_distance + self.current_speed * n_hours

#Create a list that consists of 10 car objects created using a loop.
#The maximum speed of each new car is a random value between (100 to 200)km/h.
#The registration numbers are created as follows: "ABC-1", "ABC-2" and so on. Now the race begins.
cars=[]
for i in range(1,11):
    maximum_speed= random.randint(100, 200)
    car= Car(f"ABC-{i}", maximum_speed)
    cars.append(car)

#One per every hour of the race, the following operations are performed:
#Each car's speed is changed(speed is a random value between -10km/h and +15km/h).This is done using the accelerate method.
race_on= True
while race_on:
    for car in cars:
        new_speed= random.randint(-10, 15)
        car.accelerate(new_speed)

#Each car is made to drive for 1 hour(the drive method).The race continues until one of the cars has advanced at least 10,000km.
        car.drive(1)
        if car.traveled_distance >=10000:
            race_on= False
            break

#Finally, the properties of each car are printed out formatted into a clear table.
print(f"Reg No - Max Speed - Current Speed - Distance")
for car in cars:
    print(f"{car.registration_number} - {car.maximum_speed} - {car.current_speed} - {car.traveled_distance}")