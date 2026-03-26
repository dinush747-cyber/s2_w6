def access_control(allowed_types):
    def decorator(func):
        def wrapper(self, vehicle):
            if vehicle.vehicle_type not in allowed_types:
                print(f"Access denied for {vehicle.vehicle_type} vehicles")
            else:
                return func(self, vehicle)
        return wrapper
    return decorator
class Vehicle:
    def __init__(self, plate: str, vehicle_type):
        self.plate = plate
        self.vehicle_type = vehicle_type
    @classmethod
    def from_entry_log(cls, log):
        plate, type1 = log.split(":")
        return cls(plate, type1)
    @staticmethod
    def is_valid_plate(plate):
        return len(plate) == 7
class ParkingGarage:
    _all_garages = []
    def __init__(self, name, capacity: int):
        self.name = name
        self.maximum_capacity = capacity
        self._spaces = {}
        ParkingGarage._all_garages.append(self)
    @access_control(["car", "motorcycle"])
    def park(self, vehicle):
        if len(self._spaces) == self.maximum_capacity:
            print(f"{self.name} is full")
            return False
        else:
            self._spaces[vehicle.plate] = vehicle
            return True
    def remove(self, plate):
        if plate not in self._spaces:
            print(f"Vehicle {plate} not found")
        else:
            del self._spaces[plate]
    def available_spaces(self):
        return self.maximum_capacity - len(self._spaces)
    def occupancy_rate(self):
        return round((len(self._spaces) / self.maximum_capacity)* 100, 1)
    @classmethod
    def total_parked(cls):
        total_num = 0
        for garage in cls._all_garages:
            total_num += len(garage._spaces)
        return total_num

v1 = Vehicle("AB1234C", "car")
v2 = Vehicle.from_entry_log("XY9876Z:motorcycle")
v3 = Vehicle("TR5555K", "truck")

print(Vehicle.is_valid_plate("AB1234C"))
print(Vehicle.is_valid_plate("AB12"))

g = ParkingGarage("Central", 2)

g.park(v1)
g.park(v3)
g.park(v2)
g.park(Vehicle("CD4444E", "car"))

g.remove("AB1234C")

print(f"Available: {g.available_spaces()}")
print(f"Occupancy: {g.occupancy_rate()}%")
print(f"Total parked: {ParkingGarage.total_parked()}")