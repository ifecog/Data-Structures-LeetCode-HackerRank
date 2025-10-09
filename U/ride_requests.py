"""You're given an array of ride requests where each request contains [pickup_time, dropoff_time]. A rider can only share the vehicle if their trip doesn't overlap with others already in the vehicle. Write a function maxPoolMatches(requests) that returns the maximum number of riders one driver can serve."""


def maxPoolMatches(requests):
    requests.sort(key=lambda i: i[1])
    
    riders = 0
    end_time = -1
    
    for pickup, dropoff in requests:
        if pickup >= end_time:
            riders += 1
            end_time = dropoff
    
    return riders


# Example
requests = [[1,3], [2,5], [4,7], [8,10]]
print(maxPoolMatches(requests))
            