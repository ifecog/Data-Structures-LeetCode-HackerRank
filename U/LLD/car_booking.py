from enum import Enum
import threading


class CarType(Enum):
    SEDAN = 1
    SUV = 2
    TRUCK = 3
    LUXURY = 4


class BookingStrategy(Enum):
    FIRST_FIT = 1
    MINIMIZE_WASTAGE = 2


class Car:
    def __init__(self, car_id: int, make: str, model: str, car_type: CarType):
        self.car_id = car_id
        self.make = make
        self.model = model
        self.car_type = car_type
        self.bookings = []  # list of [start_date, end_date]
        self.lock = threading.Lock()


class BookingSystem:
    def __init__(self):
        self.cars = {}  # car_id -> Car
        self.lock = threading.Lock()

    def addCar(self, car: Car):
        with self.lock:
            if car.car_id in self.cars:
                raise ValueError(f"Car with ID {car.car_id} already exists.")
            self.cars[car.car_id] = car

    def isCarAvailable(self, car: Car, start_date: int, end_date: int) -> bool:
        with self.lock:
            for booking in car.bookings:
                if not (end_date <= booking[0] or start_date >= booking[1]):
                    return False
            return True

    def getAllAvailableCars(self, start_date: int, end_date: int):
        available_cars = []
        with self.lock:
            for car in self.cars.values():
                if self.isCarAvailable(car, start_date, end_date):
                    available_cars.append(car)
        return available_cars

    def reserveCar(self, car_id: int, start_date: int, end_date: int):
        with self.lock:
            if car_id not in self.cars:
                raise KeyError(f"Car ID {car_id} not found.")

            car = self.cars[car_id]

            if not self.isCarAvailable(car, start_date, end_date):
                raise ValueError(f"Car {car_id} is not available from {start_date} to {end_date}.")

            car.bookings.append([start_date, end_date])
            car.bookings.sort()

            return True

    def findBestAvailableCar(self, start_date: int, end_date: int, strategy: BookingStrategy):
        available_cars = self.getAllAvailableCars(start_date, end_date)
        if not available_cars:
            return None

        if strategy == BookingStrategy.FIRST_FIT:
            return available_cars[0]

        elif strategy == BookingStrategy.MINIMIZE_WASTAGE:
            min_waste = float('inf')
            best_car = None

            for car in available_cars:
                for booking in sorted(car.bookings):
                    if booking[0] > end_date:
                        waste = booking[0] - end_date
                        if waste < min_waste:
                            min_waste = waste
                            best_car = car
                        break

                if not best_car:
                    best_car = car

            return best_car

        raise ValueError("Unknown booking strategy.")

    

# Example usage
if __name__ == "__main__":
    # Initialize system
    system = BookingSystem()
    system.add_car(Car(1, "Honda", "Accord", CarType.SEDAN))
    system.add_car(Car(2, "Jeep", "Wrangler", CarType.SUV))
    
    # Make some bookings
    system.reserve_car(1, 10, 12)
    system.reserve_car(2, 13, 15)
    
    # Check availability
    print("Available cars 10-12:", [c.car_id for c in system.get_all_available_cars(10, 12)])
    print("Available cars 11-13:", [c.car_id for c in system.get_all_available_cars(11, 13)])
    
    # Try to book
    print("Booking 1 11-13:", system.reserve_car(1, 11, 13))  # Should fail
    print("Booking 2 16-18:", system.reserve_car(2, 16, 18))  # Should succeed
    
    # Use strategy
    car = system.find_best_available_car(16, 18, BookingStrategy.MINIMIZE_WASTAGE)
    print("Best car for 16-18:", car.car_id if car else None)        