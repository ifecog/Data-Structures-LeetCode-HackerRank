"""There are n gas stations along a circular route, where the amount of gas at the ith station is gas[i].

You have a car with an unlimited gas tank and it costs cost[i] of gas to travel from the ith station to its next (i + 1)th station. You begin the journey with an empty tank at one of the gas stations.

Given two integer arrays gas and cost, return the starting gas station's index if you can travel around the circuit once in the clockwise direction, otherwise return -1. If there exists a solution, it is guaranteed to be unique."""

def canCompleteCircuit(gas, cost):
    total_tank = 0 # Total gas - total cost
    curr_tank = 0 # Running gas while simulating
    start_index = 0 
    
    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total_tank += diff
        curr_tank += diff
        
        # If we cannot reach the next station from here, reset
        if curr_tank < 0:
            curr_tank = 0
            start_index = i + 1
            
    return start_index if total_tank >= 0 else -1