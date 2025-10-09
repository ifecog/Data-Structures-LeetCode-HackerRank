"""
1152. Analyze User Website Visit Pattern

We are given some website visits: the user with name username[i] visited the website website[i] at time timestamp[i].

A 3-sequence is a list of websites of length 3 sorted in ascending order by the time of their visits.  (The websites in a 3-sequence are not necessarily distinct.)

Find the 3-sequence visited by the largest number of users. If there is more than one solution, return the lexicographically smallest such 3-sequence."""

from collections import defaultdict
from itertools import combinations

def mostVisitedPattern(username, timestamp, website):
    # 1. Sort data by timestamp
    data = sorted(zip(timestamp, username, website))
    
    # 2. Goup websites visited by each user
    user_history = defaultdict(list)
    for time, user, site in data:
        user_history[user].append(site)
    print(user_history)
        
    # 3. For each user, find all unique 3-sequences
    sequence_count = defaultdict(set)
    for user, sites in user_history.items():
        sequences = set(combinations(sites, 3))
        for seq in sequences:
            sequence_count[seq].add(user)
            
    print(sequence_count)
            
    # 4. Find the sequence with the most users
    max_count = 0
    result = tuple()
    for seq, users in sequence_count.items():
        count = len(users)
        if count > max_count or (count == max_count and seq < result):
            max_count = count
            result = seq
            
    return list(result)
    
# Example usage
username = ["joe","joe","joe","james","james","james","james","mary","mary","mary"]
timestamp = [1,2,3,4,5,6,7,8,9,10]
website = ["home","about","career","home","cart","maps","home","home","about","career"]

print(mostVisitedPattern(username, timestamp, website))