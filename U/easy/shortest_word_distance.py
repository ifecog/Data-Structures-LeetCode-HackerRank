"""Given an array of strings wordsDict and two different strings that already exist in the array word1 and word2, return the shortest distance between these two words in the list."""

from typing import List

def shortestDistance(wordsDict: List[str], word1: str, word2: str) -> int:
    idx1 = -1
    idx2 = -1
    min_dist = float('inf')

    for i, word in enumerate(wordsDict):
        if word == word1:
            idx1 = i
        elif word == word2:
            idx2 = i

        if idx1 != -1 and idx2 != -1:
            min_dist = min(min_dist, abs(idx1 - idx2))

    return min_dist

wordsDict = ["practice", "makes", "perfect", "coding", "makes"]
word1 = "coding"
word2 = "practice"
print(shortestDistance(wordsDict, word1, word2))