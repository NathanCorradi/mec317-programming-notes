"""
A class that can be used to represent a car.
This module/library is linked and/or dependent on another library called electic_car.
"""

class Car:
    """Representing commonalities about cars."""
    def __init__(self, make, model, year):
        """Initialize attributes to describe cars"""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0
    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name"""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    def read_odometer(self):
        """A printed statement showing the cares milage"""
        print(f"This car has {self.odometer_reading} km on it.")
    def update_odometer(self, milage):
        """
        Set the odometer reading to a given value. 
        Reject the change if new is lower than old value. 
        """
        if milage>= self.odometer_reading:
            self.odometer_reading = milage
        else:
            print("Rolling back an odometer is a felony!")
    def increment_odometer(self, km):
        """Add the given amount to the odometer reading"""
        self.odometer_reading += km

