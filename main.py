class Vehicle:
    def __init__(self, capacity):
        self.capacity = capacity

class Bus(Vehicle):
    def __init__(self, capacity, fare_per_passenger):
        super().__init__(capacity)
        self.fare_per_passenger = fare_per_passenger

    def total_fare(self):
        return self.capacity * self.fare_per_passenger

bus = Bus(40, 3)
print(bus.total_fare())