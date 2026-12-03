"""A set of classes that can be used to represent electric cars"""
from car_number_two import Car


class Battery:
    """A model for the batteries of electrive cars"""
    def __init__(self, battery_size = 60):
        """Initialize of the batteries attibutes"""
        self.battery_size = battery_size
    def describe_battery(self):
        """Print a statement describing the battery size"""
        print(f"This car has a {self.battery_size} -KWh battery")
    def get_range(self):
        """Prints a statement about the range of the battery"""
        if self.battery_size == 60:
            max_range = 260
        elif self.battery_size == 100:
            max_range = 316
        print(f"This car can go about {max_range} km on a full charge.")

class ElectricCar(Car):
    """Represents aspects of a car, specific to electric cars"""
    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attriutes specific to an electic car. 
        """
        super().__init__(make, model, year)
        self.battery = Battery()
