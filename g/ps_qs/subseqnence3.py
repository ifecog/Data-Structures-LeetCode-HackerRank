"""given a string s and a list of strings st.

A string is special if its length >= 3 and it is a subsequence of the string s, and the string should be present in st.

given a string s and st, return true if all the subsequences(length >= 3) are special words. else return false."""

def allSubsequencesSpecial(s, st):
    n = len(s)
    st_set = set(st)
    
    def generate_subsequences(index, path):
        if len(path) >= 3:
            if ''.join(path) not in st_set:
                return False
            
        # Try adding more characters
        for i in range(index, n):
            path.append(s[i])
            if not generate_subsequences(i + 1, path):
                return False
            path.pop()
        
        return True
    
    return generate_subsequences(0, [])
    
    
# def allSubsequencesSpecial(s, st):
#     n = len(s)
#     st_set = set(st)
    
#     for i in range(n):
#         for j in range(i+1, n):
#             for k in range(j+1, n):
#                 subseq = s[i] + s[j] + s[k]
#                 if subseq not in st_set:
#                     return False
    
#     return True

s = "abcde"
st = ["abc", "abd", "abe", "acd", "ace", "ade", "bcd", "bce", "bde", "cde", 
      "abcd", "abce", "abde", "acde", "bcde", "abcde"]
print(allSubsequencesSpecial(s, st)) 