"""Given a string word, compress it using the following algorithm:

Begin with an empty string comp. While word is not empty, use the following operation:
Remove a maximum length prefix of word made of a single character c repeating at most 9 times.
Append the length of the prefix followed by c to comp.
Return the string comp."""

def compress(word):
    if not word:
        return ""
    
    n = len(word)
    i = 0
    comp = []
    
    while i < n:
        char = word[i]
        count = 0
        
        # Count how many repeated characters up to n
        while i + count < n and word[i + count] == char:
            count += 1
            
        # Emit chunks of at most 9
        j = 0
        while j < count:
            chunk = min(9, count - j)
            comp.append(str(chunk))
            comp.append(char)
            j += chunk
            
        i += count
        
    return ''.join(comp)


# Example usage
word = "aaaaaaaaaaaaaabb"
print(compress(word))