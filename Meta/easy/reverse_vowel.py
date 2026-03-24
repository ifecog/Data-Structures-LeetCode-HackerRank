"""Given a string s, reverse only all the vowels in the string and return it.

The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once."""


def reverseVowels(s: str):
    vowels = set('aeiouAEIOU')
    
    # Convert string to list since strings are immutable
    chars = list(s)
    
    left, right = 0, len(chars) - 1
    
    while left < right:
        while left < right and s[left] not in vowels:
            left += 1
        while left < right and s[right] not in vowels:
            right -= 1
        
        # Swap the vowels
        chars[left], chars[right] = chars[right], chars[left]
        
        left += 1
        right -= 1
    
    return ''.join(chars)


s = "IceCreAm"
print(reverseVowels(s)) 