"""Given an input string , reverse the string word by word. 

Example:

Input:  ["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"]
Output: ["b","l","u","e"," ","i","s"," ","s","k","y"," ","t","h","e"]

Note: 

    A word is defined as a sequence of non-space characters.
    The input string does not contain leading or trailing spaces.
    The words are always separated by a single space.

Follow up: Could you do it in-place without allocating extra space?
"""

def reverseWords(s):
    n = len(s)
    
    def reverse(left, right):
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
    
    # Reverse the entire array        
    reverse(0, n-1)
    
    # Reverse each word
    start = 0
    for i in range(n+1):
        if i == n or s[i] == ' ':
            reverse(start, i - 1)
            start = i + 1
            
    return s
    
    
example = ["t","h","e"," ","s","k","y"," ","i","s"," ","b","l","u","e"]
print(reverseWords(example))

