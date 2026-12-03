from electric_car import ElectricCar as EC, ElectricCar

my_nissan = ElectricCar('nissan', 'leaf', 2049)
print(my_nissan.get_descriptive_name())
my_nissan.battery.describe_battery()
my_nissan.battery.get_range()

my_tesla =EC('tesla','Y',2020)
print(my_tesla.get_descriptive_name())