"""Given an input string s, reverse the order of the words.

A word is defined as a sequence of non-space characters. The words in s will be separated by at least one space.

Return a string of the words in reverse order concatenated by a single space.

Note that s may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.

 """
 
def reverseWords(s):
    # s_list = s.split()
    # return ' '.join(reversed(s_list))
    res = []
    i = len(s) - 1
    
    while i >= 0:
        # Skip spaces
        while i >= 0 and s[i] == ' ':
            i -= 1
        if i < 0:
            break
        
        # Find the start of the word
        j = i
        while j >= 0 and s[j] != ' ':
            j -= 1
            
        # Append the word
        res.append(s[j+1:i+1])
        
        # Move to the character before the word
        i = j
        
    return ' '.join(res)

s = "the sky is blue"
print(reverseWords(s))