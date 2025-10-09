"""Write a function to find the longest common prefix string amongst an array of strings.

If there is no common prefix, return an empty string ""."""

def longestCommonPrefix(strs):
    if not strs:
        return ''
    
    # Start by assuming the whole first string is a prefix
    prefix = strs[0]
    
    for s in strs[1:]:
        # Reduce the prefix until it matches the start of the current string
        while not s.startswith(prefix):
            prefix = prefix[:-1] # Remove the last integer
            
            if prefix == '':
                return ''
    
    return prefix


# Example usage
strs = ["flower", "flow", "flight"]
print(longestCommonPrefix(strs))