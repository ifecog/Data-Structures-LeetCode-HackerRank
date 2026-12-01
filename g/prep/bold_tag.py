"""You are given a string s and an array of strings words.

You should add a closed pair of bold tag <b> and </b> to wrap the substrings in s that exist in words.

If two such substrings overlap, you should wrap them together with only one pair of closed bold-tag.
If two substrings wrapped by bold tags are consecutive, you should combine them.
Return s after adding the bold tags."""

def addBoldTag(s: str, words: list[str]) -> str:
    n = len(s)
    bold = [False] * n
    
    # Mark bold positions
    for word in words:
        start = s.find(word)
        while start != -1:
            for i in range(start, start + len(word)):
                bold[i] = True
            start = s.find(word, start + 1)
    
    res = []
    i = 0
    
    while i < n:
        if bold[i]:
            res.append('<b>')
            while i < n and bold[i]:
                res.append(s[i])
                i += 1
            res.append('</b>')
        else:
            res.append(s[i])
            i += 1
    
    return ''.join(res)

s = "aaabbb"
words = ["aa","b"]
print(addBoldTag(s, words))