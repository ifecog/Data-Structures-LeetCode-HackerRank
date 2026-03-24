"""You are given a string s representing a list of words. Each letter in the word has one or more options.

If there is one option, the letter is represented as is.
If there is more than one option, then curly braces delimit the options. For example, "{a,b,c}" represents options ["a", "b", "c"].
For example, if s = "a{b,c}", the first character is always 'a', but the second character can be 'b' or 'c'. The original list is ["ab", "ac"].

Return all words that can be formed in this manner, sorted in lexicographical order."""

def expand(s: str):
    if not s:
        return []
    
    # Parse the string into tokens
    tokens = []
    i = 0
    n = len(s)
    
    while i < n:
        if s[i] == '{':
            # Find the closing brace
            j = i + 1
            while j < n and s[j] != '}':
                j += 1
            
            # Extract options between the braces
            options = s[i+1:j].split(',')
            options.sort()
            tokens.append(options)
            i = j + 1
        
        else: # refular character
            tokens.append([s[i]])
            i += 1
        
    # Generate all combinations using backtracking
    res = []
    
    def backtrack(index, path):
        if index == len(tokens):
            res.append(''.join(path))
            return
        
        for option in tokens[index]:
            path.append(option)
            backtrack(index + 1, path)
            path.pop()
    
    backtrack(0, [])
    
    return res
    

s = "{a,b}c{d,e}f"
print(expand(s))