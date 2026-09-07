"""You have k servers numbered from 0 to k-1 that are being used to handle multiple requests simultaneously. Each server has infinite computational capacity but cannot handle more than one request at a time. The requests are assigned to servers according to a specific algorithm:

The ith (0-indexed) request arrives.
If all servers are busy, the request is dropped (not handled at all).
If the (i % k)th server is available, assign the request to that server.
Otherwise, assign the request to the next available server (wrapping around the list of servers and starting from 0 if necessary). For example, if the ith server is busy, try to assign the request to the (i+1)th server, then the (i+2)th server, and so on.
You are given a strictly increasing array arrival of positive integers, where arrival[i] represents the arrival time of the ith request, and another array load, where load[i] represents the load of the ith request (the time it takes to complete). Your goal is to find the busiest server(s). A server is considered busiest if it handled the most number of requests successfully among all the servers.

Return a list containing the IDs (0-indexed) of the busiest server(s). You may return the IDs in any order."""
import bisect
import heapq


def busiestServers(k, arrival, load):
    request_count = [0] * k
    busy_servers = []  # (end_time, server_id)
    available_servers = list(range(k))  # keep sorted
    
    for i, start_time in enumerate(arrival):
        # Free servers that have finished
        while busy_servers and busy_servers[0][0] <= start_time:
            _, server_id = heapq.heappop(busy_servers)
            bisect.insort(available_servers, server_id)
        
        if not available_servers:
            continue  # Request dropped
        
        # Find next available server starting from i % k
        target = i % k
        idx = bisect.bisect_left(available_servers, target)
        if idx == len(available_servers):
            idx = 0  # wrap around
        server_id = available_servers.pop(idx)

        # Schedule request
        end_time = start_time + load[i]
        heapq.heappush(busy_servers, (end_time, server_id))
        request_count[server_id] += 1
    
    max_requests = max(request_count)
    return [i for i, count in enumerate(request_count) if count == max_requests]
  
k = 3
arrival = [1, 2, 3, 4, 5]
load = [5, 2, 3, 3, 3]
result = busiestServers(k, arrival, load)
print(result)