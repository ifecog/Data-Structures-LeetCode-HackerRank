def leastInterval(tasks, n):
    """
    You are given an array of CPU tasks, each labeled with a letter from A to Z, and a number n. Each CPU interval can be idle or allow the completion of one task. Tasks can be completed in any order, but there's a constraint: there has to be a gap of at least n intervals between two tasks with the same label.

    Return the minimum number of CPU intervals required to complete all tasks.

    Args:
        tasks (array): an array of tacks
        n (int): an interger number
    """
    
from collections import Counter

def leastInterval(tasks, n):
    freq = Counter(tasks)
    # Find the most frequent task'/tasks
    max_freq = max(freq.values())
    # Count how many tasks have this frequency
    max_count = sum(1 for task in freq if freq[task] == max_freq)
    
    # Compute the minimal intervals needed
    part_count = max_freq - 1
    part_length = n + 1
    empty_slots = part_count * part_length + max_count
    
    return max(len(tasks), empty_slots)

# Example usage:
tasks = ["A", "A", "A", "B", "B", "B"]
n = 2
print("Minimum CPU intervals:", leastInterval(tasks, n))
# ABidleABidleAB
    