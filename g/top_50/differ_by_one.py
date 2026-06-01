"""Given a list of strings dict where all the strings are of the same length.

Return true if there are 2 strings that only differ by 1 character in the same index, otherwise return false."""

def differByOne(dict):
    L = len(dict[0])
    
    for j in range(L):
        seen = set()
        for word in dict:
            key = (word[:j], word[j+1:])
            if key in seen:
                return True
            seen.add(key)
            
    return False


dict = ["abcd","abce","abxd"]
print(differByOne(dict))



# def differByOne(dict: list[str]) -> bool:
#     n, m = len(dict), len(dict[0])
#     if n == 0 or m == 0:
#         return False
        
#     mod = 10**11 + 7
#     base = 26
#     powers = [1] * m
#     for i in range(1, m):
#         powers[i] = (powers[i-1] * base) % mod
        
#     # Compute hash for each word
#     hashes = [0] * n
#     for i, word in enumerate(dict):
#         h = 0
#         for ch in word:
#             h = (h * base + (ord(ch) - ord('a'))) % mod
#         hashes[i] = h
        
#     # For each position j, remove its contribution and check duplicates
#     for j in range(m):
#         seen = {}
#         for i, word in enumerate(dict):
#             # Hash without char at j
#             val = (ord(word[j]) - ord('a')) * powers[m-1-j] % mod
#             reduced_hash = (hashes[i] - val) % mod
#             if reduced_hash in seen:
#                 # Double-check to avoid hash collision (optional step)
#                 if dict[seen[reduced_hash]][:j] == word[:j] and dict[seen[reduced_hash]][j+1:] == word[j+1:]:
#                     return True
#             seen[reduced_hash] = i
#     return False
