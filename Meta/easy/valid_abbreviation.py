"""Given a non-empty string s and an abbreviation abbr, return whether the string matches with the given abbreviation.


A string such as "word" contains only the following valid abbreviations:"""

def validWordAbbreviation(s, abbr):
    i, j = 0, 0
    m, n = len(s), len(abbr)
    
    while i < m and j < n:
        # Case 1: Matching character
        if abbr[j].isalpha():
            if s[i] != abbr[j]:
                return False
            i += 1
            j += 1

        # Case 2: digit -> skip characters
        else:
            if abbr[j] == '0': # leading zero not allowed
                return False
            
            num = 0
            while j < n and abbr[j].isdigit():
                num = num * 10 + int(abbr[j])
                j += 1
            
            i += num # skip num characters in s
    
    return i == m and j == n
            
            
# Example usage
word = "apple"
abbr = "a3e"
print(validWordAbbreviation(word, abbr))