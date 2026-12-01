"""You are given a list of logs for jobs, requests, or RPC calls.

Each log entry contains:
a job id
a timestamp
an event type: START or END
You are also given an integer timeoutThreshold.

A job starts when its START log appears and finishes when its matching END log appears.

A job is considered timed out if either:
its END log appears and endTimestamp - startTimestamp > timeoutThreshold, or
at a current scan timestamp t, if t - startTimestamp > timeoutThreshold even though its END log has not appeared yet.
Process the logs in chronological order and detect the earliest timeout that becomes known while scanning the logs.

Return the id of the first job that is detected to have timed out."""

import heapq


def findFirstTimeOut(logs, threshold):
    active = {} # job_id -> start_time
    heap = [] # (timeout_time, job_id) timeout_time = start + threshold
    
    for job_id, timestamp, event in logs:
        # 1. Process pending timeouts
        while heap and heap[0][0] < timestamp:
            timeout_time, j = heapq.heappop(heap)
            
            # still active -> real timeout
            if j in active:
                return j
        
        # 2. Process the current log
        if event == "START":
            active[job_id] = timestamp
            heapq.heappush(heap, (timestamp + threshold, job_id))
        
        else:
            if job_id in active:
                start = active[job_id]
                
                # Check timeout on end
                if timestamp - start > threshold:
                    return job_id
                
                del active[job_id]
                

    # Final check after logs
    while heap:
        timeout_time, j = heapq.heappop(heap)
        if j in active:
            return j
    
    return None

logs = [
    (1, 1, "START"),
    (2, 2, "START"),
    (1, 4, "END"),
    (3, 8, "START"),
    (3, 15, "END")
]
threshold = 3
print(findFirstTimeOut(logs, threshold))