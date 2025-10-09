"""Given a string s consisting of words and spaces, return the length of the last word in the string.

A word is a maximal substring consisting of non-space characters only."""

def lengthOfLastWord(s):
    i = len(s) - 1
    length = 0
    
    # 1. Skip trailing spaces
    while i >= 0 and s[i] == ' ':
        i -= 1
        
    # 2. Count characters of the last word
    while i >= 0 and s[i] != ' ':
        length += 1
        i -= 1
    
    return length

def lengthOfLastWord2(s):
    s_list = s.split()
    print(s_list)
    return len(s_list[-1])


# Example usage
s = "   fly me   to   the moon  "
print(lengthOfLastWord2(s))
    