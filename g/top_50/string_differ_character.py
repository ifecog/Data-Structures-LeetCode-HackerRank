"""
1554. Strings Differ by One Character

Given a list of strings dict where all the strings are of the same length.

Return True if there are 2 strings that only differ by 1 character in the same index, otherwise return False.

Follow up: Could you solve this problem in O(n*m) where n is the length of dict and m is the length of each string."""

def differByOne(dict):
    seen = set()
    
    for word in dict:
        for i in range(len(word)):
            # Create a new word by replacing one char with '*
            masked = word[:i] + '*' + word[i+1:]
            if masked in seen:
                return True
            seen.add(masked)
            
    return False

# Example usage
dict = ["abcd","acbd", "aacd"]
print(differByOne(dict))