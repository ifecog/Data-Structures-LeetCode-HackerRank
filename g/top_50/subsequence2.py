"""Given a string s and an array of strings words, return the number of words[i] that is a subsequence of s.

A subsequence of a string is a new string generated from the original string with some characters (can be none) deleted without changing the relative order of the remaining characters.

For example, "ace" is a subsequence of "abcde"."""

from collections import defaultdict

def numMatchingSubseq(s, words):
    waiting = defaultdict(list)  # Maps char -> list of iterators waiting for that char

    # Initialize the waiting dictionary
    for word in words:
        # Append the rest of the word (as an iterator) under the first char
        waiting[word[0]].append(iter(word[1:]))

    count = 0  # To count how many words are fully matched subsequences

    # Traverse the characters of s
    for char in s:
        current_waiting = waiting[char]  # List of iterators waiting for this character
        waiting[char] = []  # Clear this slot; we’ll refill it below

        # Advance each iterator
        for it in current_waiting:
            next_char = next(it, None)  # Move to the next char in the word
            if next_char is None:
                count += 1  # The iterator is exhausted — it matched fully
            else:
                waiting[next_char].append(it)  # Put the iterator under its next needed char

    return count



# Example usage
s = "abcde"
words = ["a", "bb", "acd", "ace"]
print("Number of matching subsequences:", numMatchingSubseq(s, words))