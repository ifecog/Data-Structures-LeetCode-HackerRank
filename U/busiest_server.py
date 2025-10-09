"""You have k servers numbered from 0 to k-1 that are being used to handle multiple requests simultaneously. Each server has infinite computational capacity but cannot handle more than one request at a time. The requests are assigned to servers according to a specific algorithm:

    The ith (0-indexed) request arrives.
    If all servers are busy, the request is dropped (not handled at all).
    If the (i % k)th server is available, assign the request to that server.
    Otherwise, assign the request to the next available server (wrapping around the list of servers and starting from 0 if necessary). For example, if the ith server is busy, try to assign the request to the (i+1)th server, then the (i+2)th server, and so on.

You are given a strictly increasing array arrival of positive integers, where arrival[i] represents the arrival time of the ith request, and another array load, where load[i] represents the load of the ith request (the time it takes to complete). Your goal is to find the busiest server(s). A server is considered busiest if it handled the most number of requests successfully among all the servers.

Return a list containing the IDs (0-indexed) of the busiest server(s). You may return the IDs in any order."""

import heapq
from sortedcontainers import SortedList

def busiestServers(k, arrival, load):
    available_servers = SortedList(range(k))
    busy_servers = []
    request_count = [0] * k
    
    for i, start_time in enumerate(arrival):
        while busy_servers and busy_servers[0][0] <= start_time:
            end_time, server_id = heapq.heappop(busy_servers)
            available_servers.add(server_id)
        
        if not available_servers:
            continue
        
        idx = available_servers.bisect_left(i % k)
        if idx == len(available_servers):
            idx = 0
            
        server = available_servers[idx]
        available_servers.remove(server)
        heapq.heappush(busy_servers, (start_time + load[i], server))
        request_count[server] += 1
        
    print(request_count)
        
    max_requests = max(request_count)
    return [i for i, count in enumerate(request_count) if count == max_requests]


k = 3
arrival = [1, 2, 3, 4, 5]
load = [5, 2, 3, 3, 3]
result = busiestServers(k, arrival, load)
print(result)