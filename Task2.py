class Car:
    def __init__(self, registration_number, maximum_speed, current_speed=0, traveled_distance=0):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = current_speed
        self.traveled_distance = traveled_distance

#Extend the program by adding an accelerate method into the new class.
    def accelerate(self, new_speed):
        self.current_speed= self.current_speed+ new_speed

#The method should receive the change of speed(km/h) as a parameter. If the change is negative, the car reduces speed.
#The method must change the value of the speed property of the object.
#The speed of the car must stay below the set maximum and cannot be less than zero.
        if self.current_speed > self.maximum_speed:
            self.current_speed = self.maximum_speed
        elif self.current_speed < 0:
            self.current_speed = 0

#Extend the main program so that the speed of the car is first increased by +30km/h, then +70km/h and finally +50km/h.
car= Car("ABC-123", 142)
car.accelerate(30)
car.accelerate(70)
car.accelerate(50)

#Then print out the current speed of the car.
print(f"The current speed is {car.current_speed}km/h.")

#Finally, use the emergency brake by forcing a -200km/h change on the speed and then print out the final speed.
#The traveled distance does not have to be updated yet.
car.accelerate(-200)
print(f"The final speed is {car.current_speed}km/h.")