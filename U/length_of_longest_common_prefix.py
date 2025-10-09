"""You are given two arrays with positive integers arr1 and arr2.

A prefix of a positive integer is an integer formed by one or more of its digits, starting from its leftmost digit. For example, 123 is a prefix of the integer 12345, while 234 is not.

A common prefix of two integers a and b is an integer c, such that c is a prefix of both a and b. For example, 5655359 and 56554 have common prefixes 565 and 5655 while 1223 and 43456 do not have a common prefix.

You need to find the length of the longest common prefix between all pairs of integers (x, y) such that x belongs to arr1 and y belongs to arr2.

Return the length of the longest common prefix among all pairs. If no common prefix exists among them, return 0."""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        
def longestCommonPrefix(arr1, arr2):
    # Build trie from arr1
    trie = Trie()
    for num in arr1:
        trie.insert(str(num))
    
    longest = 0
    
    # For each number in arr2, traverse the trie
    for num in arr2:
        node = trie.root
        current_length = 0
        
        for ch in str(num):
            # If the current digit exists in the trie, continue traversal
            if ch in node.children:
                node = node.children[ch]
                current_length += 1
            else:
                break
    
        longest = max(longest, current_length)
    
    return longest

# Example usage
arr1 = [1,10,100]
arr2 = [1000]
print(longestCommonPrefix(arr1, arr2))