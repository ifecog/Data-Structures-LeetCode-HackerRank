"""Given N cars and a list of rental requests (each with pickupTime, returnTime, and id), assign cars to maximize utilization while using the minimum number of cars possible. Each car can serve multiple requests as long as they don't overlap in time. For example, if Request A returns at time 5 and Request B picks up at time 5, the same car can serve both requests"""

import heapq


def assignCars(N: int, requests: list[dict]) -> list[dict]:
    # Sort requesst by the pickup time
    requests.sort(key=lambda i: i['pickup'])
    
    busy_cars = [] # return_time, car_id
    
    # Pool of available car IDs
    available_cars = list(range(N))
    heapq.heapify(available_cars)
    
    assignment = {} # requestId: carId
    max_cars_used = 0
    
    for req in requests:
        pickup = req['pickup']
        dropoff = req['return']
        req_id = req['id']
        
        # Free cars that have completed their rentals
        while busy_cars and busy_cars[0][0] <= pickup:
            _, freed_car = heapq.heappop(busy_cars)
            heapq.heappush(available_cars, freed_car)
            
        # Assign the car
        if not available_cars:
            raise ValueError('Not enough time to satisfy requests.')
        
        car_id = heapq.heappop(available_cars)
        assignment[req_id] = car_id
        
        # Mark car as busy
        heapq.heappush(busy_cars, (dropoff, car_id))
        max_cars_used = max(max_cars_used, len(busy_cars))
        
    return [
        {'request_id': k, 'car_id': v} for k, v in assignment.items()
    ], max_cars_used
    
    
N = 3
requests = [
  {"id": 1, "pickup": 0, "return": 5},
  {"id": 2, "pickup": 2, "return": 7},
  {"id": 3, "pickup": 5, "return": 9}
]
print(assignCars(N, requests))

# [
#   {requestId: 1, carId: 0},
#   {requestId: 2, carId: 1},
#   {requestId: 3, carId: 0}
# ]