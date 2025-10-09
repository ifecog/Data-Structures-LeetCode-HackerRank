"""Given a string s, you can transform every letter individually to be lowercase or uppercase to create another string.

Return a list of all possible strings we could create. Return the output in any order."""

def letterCasePermutation(s):
    result = []
    
    def backtrack(index, path):
        # Base case: If we've reached the end of the string, add the result
        if index == len(s):
            result.append(''.join(path))
            return
        
        char = s[index]
        
        if char.isalpha():
            # Recurse with lowercase
            path.append(char.lower())
            backtrack(index + 1, path)
            path.pop() # Backtrack
            
            # Recurse with uppercase
            path.append(char.upper())
            backtrack(index + 1, path)
            path.pop()
        
        else:
            # If it is a digit, just move on
            path.append(char)
            backtrack(index + 1, path)
            path.pop()
            
    backtrack(0, [])
    
    return result

# Example usage
s = "a1b2"
print(letterCasePermutation(s))