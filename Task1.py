#A Car class that has the following properties:registration number, maximum speed, current speed & traveled distance.
#Add a class initializer that sets the first two of the properties based on parameter values.
#The current speed and traveled distance of a new car must be automatically set to zero.
class Car:
    def __init__(self, registration_number, maximum_speed, current_speed=0, traveled_distance=0):
        self.registration_number = registration_number
        self.maximum_speed = maximum_speed
        self.current_speed = current_speed
        self.traveled_distance = traveled_distance

#Write a main program where you create a new car(registration number ABC-123, maximum speed 142 km/h).
car= Car("ABC-123", 142)

#Finally, print out all the properties of the new car.
print(
    f"Registration number: {car.registration_number}\nMaximum speed: {car.maximum_speed}km/h\n"
    f"Current speed: {car.current_speed}\nTraveled distance: {car.traveled_distance}")



