from collections import Counter

def findAnagrams(s: str, p: str) -> list[int]:
    if not s and not p:
        return []

    res = []

    len_s, len_p = len(s), len(p)
    if len(s) < len(p):
        return []

    p_counter = Counter(p)
    win_counter = Counter(s[:len_p])

    if p_counter == win_counter:
        res.append(0)

    for i in range(len_p, len_s):
        win_counter[s[i]] += 1
        
        win_counter[s[i - len_p]] -= 1
        if win_counter[s[i - len_p]] == 0:
            del win_counter[s[i - len_p]]

        if p_counter == win_counter:
            res.append(i - len_p + 1)

    return res    

s = "cbaebabacd"
p = "abc"
print(findAnagrams(s, p))