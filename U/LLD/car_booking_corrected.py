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
        self.lock = threading.RLock()  # Use RLock for nested calls

class BookingSystem:
    def __init__(self):
        self.cars = {}  # car_id -> Car
        self.cars_lock = threading.RLock()  # For cars dictionary operations
    
    def addCar(self, car: Car):
        with self.cars_lock:
            if car.car_id in self.cars:
                raise ValueError(f"Car with ID {car.car_id} already exists.")
            self.cars[car.car_id] = car
    
    def isCarAvailable(self, car: Car, start_date: int, end_date: int) -> bool:
        """Check if car is available for the given date range"""
        with car.lock:  # Lock the specific car, not the entire system
            for booking in car.bookings:
                # Check for overlap: booking overlaps if NOT (booking ends before start OR booking starts after end)
                if not (booking[1] <= start_date or booking[0] >= end_date):
                    return False
            return True
    
    def getAllAvailableCars(self, start_date: int, end_date: int):
        """Get all cars available for the given date range"""
        available_cars = []
        with self.cars_lock:
            # Create a snapshot of cars to avoid holding lock too long
            cars_snapshot = list(self.cars.values())
        
        # Check availability without holding the main lock
        for car in cars_snapshot:
            if self.isCarAvailable(car, start_date, end_date):
                available_cars.append(car)
        return available_cars
    
    def reserveCar(self, car_id: int, start_date: int, end_date: int):
        """Reserve a specific car for the given date range"""
        with self.cars_lock:
            if car_id not in self.cars:
                raise KeyError(f"Car ID {car_id} not found.")
            car = self.cars[car_id]
        
        # Now work with the specific car using its lock
        with car.lock:
            if not self._isCarAvailableUnsafe(car, start_date, end_date):
                raise ValueError(f"Car {car_id} is not available from {start_date} to {end_date}.")
            
            # Insert booking in correct position to maintain sorted order
            car.bookings.append([start_date, end_date])
            car.bookings.sort()
            return True
    
    def _isCarAvailableUnsafe(self, car: Car, start_date: int, end_date: int) -> bool:
        """Internal method - assumes car is already locked"""
        for booking in car.bookings:
            if not (booking[1] <= start_date or booking[0] >= end_date):
                return False
        return True
    
    def findBestAvailableCar(self, start_date: int, end_date: int, strategy: BookingStrategy):
        """Find the best available car based on the given strategy"""
        available_cars = self.getAllAvailableCars(start_date, end_date)
        if not available_cars:
            return None
        
        if strategy == BookingStrategy.FIRST_FIT:
            return available_cars[0]
        
        elif strategy == BookingStrategy.MINIMIZE_WASTAGE:
            min_waste = float('inf')
            best_car = None
            
            for car in available_cars:
                with car.lock:  # Lock car while examining bookings
                    # Find the next booking after our end_date
                    next_booking = None
                    for booking in sorted(car.bookings):
                        if booking[0] >= end_date:
                            next_booking = booking
                            break
                    
                    if next_booking:
                        waste = next_booking[0] - end_date
                        if waste < min_waste:
                            min_waste = waste
                            best_car = car
                    else:
                        # No booking after our slot, so waste is infinite
                        # But if we haven't found any car yet, this could be our best option
                        if best_car is None:
                            best_car = car
            
            return best_car
        
        raise ValueError("Unknown booking strategy.")

    def getCarBookings(self, car_id: int):
        """Get all bookings for a specific car"""
        with self.cars_lock:
            if car_id not in self.cars:
                raise KeyError(f"Car ID {car_id} not found.")
            car = self.cars[car_id]
        
        with car.lock:
            return car.bookings.copy()  # Return a copy to avoid external modification

    def cancelBooking(self, car_id: int, start_date: int, end_date: int):
        """Cancel a booking for a specific car"""
        with self.cars_lock:
            if car_id not in self.cars:
                raise KeyError(f"Car ID {car_id} not found.")
            car = self.cars[car_id]
        
        with car.lock:
            booking_to_remove = [start_date, end_date]
            if booking_to_remove in car.bookings:
                car.bookings.remove(booking_to_remove)
                return True
            else:
                raise ValueError(f"Booking from {start_date} to {end_date} not found for car {car_id}.")


# Example usage and testing
if __name__ == "__main__":
    import concurrent.futures
    import random
    import time
    
    # Create booking system
    system = BookingSystem()
    
    # Add some cars
    for i in range(5):
        car = Car(i, f"Make{i}", f"Model{i}", CarType.SEDAN)
        system.addCar(car)
    
    def test_concurrent_bookings():
        """Test concurrent booking attempts"""
        def make_booking():
            car_id = random.randint(0, 4)
            start = random.randint(1, 10)
            end = start + random.randint(1, 5)
            try:
                result = system.reserveCar(car_id, start, end)
                print(f"✓ Booked car {car_id} from {start} to {end}")
                return True
            except (ValueError, KeyError) as e:
                print(f"✗ Failed to book car {car_id} from {start} to {end}: {e}")
                return False
        
        # Simulate concurrent booking attempts
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
            futures = [executor.submit(make_booking) for _ in range(50)]
            results = [f.result() for f in concurrent.futures.as_completed(futures)]
            successful_bookings = sum(results)
            print(f"\nTotal successful bookings: {successful_bookings}/50")
    
    print("Testing concurrent bookings...")
    test_concurrent_bookings()
    
    print("\nFinal car bookings:")
    for car_id in range(5):
        try:
            bookings = system.getCarBookings(car_id)
            print(f"Car {car_id}: {bookings}")
        except KeyError:
            print(f"Car {car_id}: Not found")