"""On a single-threaded CPU, we execute a program containing n functions. Each function has a unique ID between 0 and n-1.

Function calls are stored in a call stack: when a function call starts, its ID is pushed onto the stack, and when a function call ends, its ID is popped off the stack. The function whose ID is at the top of the stack is the current function being executed. Each time a function starts or ends, we write a log with the ID, whether it started or ended, and the timestamp.

You are given a list logs, where logs[i] represents the ith log message formatted as a string "{function_id}:{"start" | "end"}:{timestamp}". For example, "0:start:3" means a function call with function ID 0 started at the beginning of timestamp 3, and "1:end:2" means a function call with function ID 1 ended at the end of timestamp 2. Note that a function can be called multiple times, possibly recursively.

A function's exclusive time is the sum of execution times for all function calls in the program. For example, if a function is called twice, one call executing for 2 time units and another call executing for 1 time unit, the exclusive time is 2 + 1 = 3.

Return the exclusive time of each function in an array, where the value at the ith index represents the exclusive time for the function with ID i."""

def exclusiveTime(n: int, logs: list[str]) -> list[int]:   
    # Stack to simulate the call stack of function IDs
    stack = []
    
    prev_time = 0 # tracks the previous timestamp we have processed

    res = [0] * n
    
    for log in logs: # parse the log entry
        parts = log.split(':') 
        fn_id, event, timestamp = int(parts[0]), parts[1], int(parts[2])
        
        if event == 'start':
            # If another function is running, it should be stopped at this timestamp
            if stack:
                res[stack[-1]] += timestamp - prev_time
            
            stack.append(fn_id)
            prev_time = timestamp
        
        else: # event = 'end'
            # The function at the top of the stack finished executing
            finished_fn_id = stack.pop()
            
            res[finished_fn_id] += timestamp - prev_time + 1
            
            prev_time = timestamp + 1
    
    return res


n = 2
logs = ["0:start:0","1:start:2","1:end:5","0:end:6"]
print(exclusiveTime(n, logs))


from collections import defaultdict


class MultiThreadExclusiveTimeTracker:
    def __init__(self, n: int):
        self.res = [0] * n
        self.stacks = defaultdict(list) # thread_id -> [func_id1, func_id2, ...]
        self.prev_times = {} # thread_id -> timestamp
        
    def process_logs(self, log: str) -> None:
        parts = log.split(":")
        thread_id, fn_id, event, timestamp = int(parts[0]), int(parts[1]), parts[2], int(parts[3])
        
        if thread_id not in self.prev_times:
            self.prev_times[thread_id] = timestamp
        
        if event == "start":
            if self.stacks[thread_id]:
                self.res[self.stacks[thread_id][-1]] += timestamp - self.prev_times[thread_id]
            
            self.stacks[thread_id].append(fn_id)
            self.prev_times[thread_id] = timestamp
        
        else:
            finished_fn_id = self.stacks[thread_id].pop()
            self.res[finished_fn_id] += timestamp - self.prev_times[thread_id] + 1
            self.prev_times[thread_id] = timestamp + 1
            
    def get_result(self) -> list[int]:
        return self.res if self.res else []
    
    
# Example usage
n = 2
logs = [
    "0:0:start:0",  # Thread 0, Function 0 starts at time 0
    "0:1:start:2",  # Thread 0, Function 1 starts at time 2
    "0:1:end:5",    # Thread 0, Function 1 ends at time 5
    "1:0:start:3",  # Thread 1, Function 0 starts at time 3
    "1:0:end:4",    # Thread 1, Function 0 ends at time 4
    "0:0:end:6",    # Thread 0, Function 0 ends at time 6
]

tracker = MultiThreadExclusiveTimeTracker(n)
for log in logs:
    tracker.process_logs(log)

print(tracker.get_result())  #