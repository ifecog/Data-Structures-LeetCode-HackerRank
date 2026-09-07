"""Design an algorithm that accepts a stream of characters and checks if a suffix of these characters is a string of a given array of strings words.

For example, if words = ["abc", "xyz"] and the stream added the four characters (one by one) 'a', 'x', 'y', and 'z', your algorithm should detect that the suffix "xyz" of the characters "axyz" matches "xyz" from words.

Implement the StreamChecker class:

StreamChecker(String[] words) Initializes the object with the strings array words.
boolean query(char letter) Accepts a new character from the stream and returns true if any non-empty suffix from the stream forms a word that is in words.
"""
from collections import deque


# for word in words: # Naive solution
#     if stream.endswith(word):
#         return True


class StreamChecker:
    def __init__(self, words: list[str]):
        self.trie = {}
        self.stream = deque()
        self.max_len = 0
        
        for word in words:
            self.max_len = max(self.max_len, len(word))
            
            node = self.trie
            
            # Insert the word backwards
            for ch in reversed(word):
                if ch not in node:
                    node[ch] = {}
                node = node[ch]
                
            node["#"] = True # Marks the end of the word
    
    def query(self, letter: str) -> bool:
        self.stream.appendleft(letter)
        if len(self.stream) > self.max_len:
            self.stream.pop()
            
        node = self.trie
        
        for ch in self.stream:
            if ch not in node:
                return False
            node = node[ch]
            
            # If we've reached the end of a word,
            # we've found a matching suffix.
            if "#" in node:
                return True
        
        return False
    

streamChecker = StreamChecker(["cd", "f", "kl"])

print(streamChecker.query("a"))  # False
print(streamChecker.query("b"))  # False
print(streamChecker.query("c"))  # False
print(streamChecker.query("d"))  # True  ("cd")
print(streamChecker.query("e"))  # False
print(streamChecker.query("f"))  # True  ("f")