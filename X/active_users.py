"""You are given the logs for users' actions on LeetCode, and an integer k. The logs are represented by a 2D integer array logs where each logs[i] = [IDi, timei] indicates that the user with IDi performed an action at the minute timei.

Multiple users can perform actions simultaneously, and a single user can perform multiple actions in the same minute.

The user active minutes (UAM) for a given user is defined as the number of unique minutes in which the user performed an action on LeetCode. A minute can only be counted once, even if multiple actions occur during it.

You are to calculate a 1-indexed array answer of size k such that, for each j (1 <= j <= k), answer[j] is the number of users whose UAM equals j.

Return the array answer as described above."""

from collections import defaultdict

def findingUsersActiveMinutes(logs, k):
    # Build a dictionary of user -> set of unique minutes they werer active
    user_minutes = defaultdict(set)
    
    for user_id, time in logs:
        user_minutes[user_id].add(time)
        
    answer = [0] * k
    
    # Count how many users had exatly j UAMs (1 <= j <= k)
    for times in user_minutes.values():
        uam = len(times)
        
        if 1 <= uam <= k:
            answer[uam - 1] += 1
    
    return answer


# Example usage
logs = [[0,5],[1,2],[0,2],[0,5],[1,3]]
k = 5
print(findingUsersActiveMinutes(logs, k))