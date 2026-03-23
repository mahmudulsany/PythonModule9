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

#Extend the program by adding a new drive method that receives the number of hours as a parameter.
#This increases the traveled distance by how much the car has traveled in constant speed in the given time.
    def drive(self, n_hours):
        self.traveled_distance = self.traveled_distance+ self.current_speed * n_hours

#Example: The traveled distance of car object is 2000km. The current speed is 60km/h.
car= Car("ABC-123", 142, 60, 2000)

#Method call car.drive(1.5) increases the traveled distance to 2090km.
car.drive(1.5)
print(f"The travel distance is {car.traveled_distance}km")







