from enum import Enum
from threading import Lock


class CarType(Enum):
    SEDAN = 1
    SUV = 2
    TRUCK = 3
    LUXURY = 4
    SPACE_WAGON = 5
    
    
class BookingStrategy(Enum):
    FIRST_FIT = 1
    MINIMIZE_WASTAGE = 2
    
    
class Car:
    def __init__(self, car_id: int, make: str, model: str, car_type: CarType):
        self.car_id = car_id
        self.make = make
        self.model = model
        self.car_type = car_type
        self.bookings = []
        self.lock = Lock()
        
    def is_available(self, start_date: int, end_date: int):
        for s, e in self.bookings:
            if not (end_date < s or start_date > e):
                return False
        return True
    
    def add_booking(self, start_date: int, end_date: int):
        if start_date > end_date:
            raise ValueError('Invalid date range')
        
        if not self.is_available(start_date, end_date):
            return False
        
        self.bookings.append([start_date, end_date])
        self.bookings.sort()
        return True
    

class BookingSystem:
    def __init__(self):
        self.cars = {}
        self.lock = Lock()
        
    def add_car(self, car: Car):
        with self.lock:
            self.cars[car.car_id] = car
            
    def get_available_cars(self, start_date, end_date):
        available_cars = []
        with self.lock:
            for car in self.cars.values():
                if car.is_available(start_date, end_date):
                    available_cars.append(car)
        return available_cars
                
    def reserve_car(self, car_id: int, start_date: int, end_date: int):
        with self.lock:
            car = self.cars.get(car_id)
            if not car:
                return False
        return car.add_booking(start_date, end_date)
    
    def find_best_available_car(self, start_date: int, end_date: int, strategy: BookingStrategy):
        available_cars = self.get_available_cars(start_date, end_date)
        if not available_cars:
            return None
        
        if strategy == BookingStrategy.FIRST_FIT:
            return available_cars[0]
        elif strategy == BookingStrategy.MINIMIZE_WASTAGE:
            min_waste = float('inf')
            best_car = None
            
            for car in available_cars:
                future_bookings = [b for b in car.bookings if b[0] > end_date]
                if future_bookings:
                    waste = future_bookings[0][0] - end_date
                    if waste < min_waste:
                        min_waste = waste
                        best_car = car
                        
                else:
                    if best_car is None:
                        best_car = car
            return best_car
        return None 

    
if __name__ == "__main__":
    # Initialize the system
    system = BookingSystem()

    # Add cars
    car1 = Car(1, "Toyota", "Corolla", CarType.SEDAN)
    car2 = Car(2, "BMW", "X5", CarType.LUXURY)
    car3 = Car(3, "Ford", "Escape", CarType.SUV)

    system.add_car(car1)
    system.add_car(car2)
    system.add_car(car3)

    # Bookings
    print("Reserve car 1 [10, 12]:", system.reserve_car(1, 10, 12))  # True
    print("Reserve car 2 [13, 15]:", system.reserve_car(2, 13, 15))  # True

    # Availability checks
    print("Available cars [11, 13]:", [car.car_id for car in system.get_available_cars(11, 13)])
    # car1 overlaps [10, 12], car2 is free until 13, car3 is free → Output: [2, 3]

    # Try to double-book car1
    print("Reserve car 1 [11, 13]:", system.reserve_car(1, 11, 13))  # False

    # Use FIRST_FIT strategy to find and book a car
    best_fit = system.find_best_available_car(14, 16, BookingStrategy.FIRST_FIT)
    print("Best car for [14, 16] using FIRST_FIT:", best_fit.car_id if best_fit else None)
    if best_fit:
        system.reserve_car(best_fit.car_id, 14, 16)

    # Use MINIMIZE_WASTAGE strategy to find and book a car
    best_waste = system.find_best_available_car(16, 18, BookingStrategy.MINIMIZE_WASTAGE)
    print("Best car for [16, 18] using MINIMIZE_WASTAGE:", best_waste.car_id if best_waste else None)
    if best_waste:
        system.reserve_car(best_waste.car_id, 16, 18)

    # Final availability
    print("Final available cars [10, 20]:", [car.car_id for car in system.get_available_cars(10, 20)])


    
"""Design a car booking system and implement two API's.

getAllAvailableCars(int startDate, int endDate);
reserverCar(int startDate, int endDate);
Note:- Input data is coming in infinite stream format like [startDate, endDate]. Example - [10, 12], [13, 15]
This is something which I clarified as part of initial requirements discussion.

Expectation

Discuss initial requirements. Limit the scope of problem. Finalize Assumptions.
List Down Entities and models
Discuss SOLID Principles, Design Patterns and Inheritance/Interfaces
Discuss different booking startegies. Like First Fit, MinimumWastage
Write working code with all entities and helper classes. Define modularity and use Design pattern for implementation.
Finally concurrent user scenerios and if possible working demo"""