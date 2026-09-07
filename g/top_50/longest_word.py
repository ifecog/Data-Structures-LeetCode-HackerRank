"""Given a string S and a set of words D, find the longest word in D that is a subsequence of S. A subsequence is formed by deleting some characters from S without reordering the remaining ones.
Example: S = "abppplee", D = {"able","ale","apple","bale","kangaroo"} → "apple" """

def longestWord(S, D):
    answer = ""

    for word in D:
        if len(word) <= len(answer):
            continue

        if is_subsequence(word, S):
            answer = word

    return answer


def is_subsequence(word, s):
    i = j = 0

    while i < len(word) and j < len(s):
        if word[i] == s[j]:
            i += 1
        j += 1

    return i == len(word)


S = "abppplee"
D = {"able", "ale", "apple", "bale", "kangaroo"}
print(longestWord(S, D))