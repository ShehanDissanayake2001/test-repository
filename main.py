# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width 

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)

# rec = Rectangle(10, 2)

# print("length", rec.length)
# print("width", rec.width)
# print("area", rec.area())

class Vehicle:
    def __init__(self, vehicle_id, plate_number, capacity):
        self.vehicle_id = vehicle_id
        self.plate_number = plate_number 
        self.capacity = capacity 
        self._status = "Available" 

    def start(self):
        self._status = "On Trip"
        print(f"Vehicle {self.plate_number} started trip")

    def stop(self):
        self._status = "Available"
        print(f"Vehicle {self.plate_number} trip completed")

    def get_status(self):
        return self._status


class Bus(Vehicle):

    def __init__(self, vehicle_id, plate_number, capacity, route_number):
        super().__init__(vehicle_id, plate_number, capacity)
        self.route_number = route_number

    def calculate_fare(self, distance):
        return distance * 2.5

b = Bus(1, "NB-5678", 54, 101)

class Driver:
    def __init__(self, driver_id, name, license_number):
        self.driver_id = driver_id
        self.name = name
        self.license_number = license_number
        self.assigned_vehicle = None


    def assign_vehicle(self, vehicle):
        self.assigned_vehicle = vehicle
        print(f"{self.name} assigned to {vehicle.plate_number}")

class Route:
    def __init__(self, route_number, start_point, end_point, distance):
        self.route_number = route_number
        self.start_point = start_point
        self.end_point = end_point
        self.distance = distance


    def route_info(self):

      return f"Route {self.route_number}: {self.start_point} -> {self.end_point}"

class Maintenance:
    @staticmethod
    def perform_service(vehicle):
        vehicle._status = 'Under Maintenance'
        print(f"{vehicle.plate_number} is under Maintenance.")

class MiniBus(Bus):
    def calculate_fare(self, distance):
       return distance *  3.0


# Create Bus
b = Bus(1, "NB-5678", 54, 101)

print("Bus Plate:", b.plate_number)
print("Bus Status:", b.get_status())

# Start trip
b.start()
print("Bus Status After Start:", b.get_status())

# Stop trip
b.stop()
print("Bus Status After Stop:", b.get_status())

# Calculate fare
print("Fare for 10 km:", b.calculate_fare(10))


# Create Driver
d = Driver(1, "John Doe", "DL12345")
d.assign_vehicle(b)


# Create Route
r = Route(101, "City Center", "Airport", 25)
print(r.route_info())
print("Route Distance:", r.distance)


# Maintenance
Maintenance.perform_service(b)
print("Bus Status After Service:", b.get_status())


# MiniBus Example
mb = MiniBus(2, "MB-9999", 20, 202)
print("MiniBus Fare for 10 km:", mb.calculate_fare(10))