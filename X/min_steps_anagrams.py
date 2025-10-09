"""You are given two strings of the same length s and t. In one step you can choose any character of t and replace it with another character.

Return the minimum number of steps to make t an anagram of s.

An Anagram of a string is a string that contains the same characters with a different (or the same) ordering."""

from collections import Counter

def minSteps(s, t):
    count_s = Counter(s)
    count_t = Counter(t)

    steps = 0
    
    for char in count_s:
        diff = count_s[char] - count_t.get(char, 0)
        if diff > 0:
            steps += diff
    
    return steps


# Example usage
s = "bab"
t = "aba"
print(minSteps(s, t))