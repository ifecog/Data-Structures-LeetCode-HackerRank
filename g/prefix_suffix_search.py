"""Design a special dictionary that searches the words in it by a prefix and a suffix.

Implement the WordFilter class:

WordFilter(string[] words) Initializes the object with the words in the dictionary.
f(string pref, string suff) Returns the index of the word in the dictionary, which has the prefix pref and the suffix suff. If there is more than one valid index, return the largest of them. If there is no such word in the dictionary, return -1."""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.weight = -1

class WordFilter:
    def __init__(self, words: list[str]):
        self.root = TrieNode()
        
        for weight, word in enumerate(words):
            # word + '{' + word  →  e.g., "apple{apple"
            # Insert all suffix-prefix combinations
            combined = word + '{' + word
            n = len(word)
            
            for i in range(n + 1):  # start from each suffix position
                node = self.root
                
                for ch in combined[i:]:
                    if ch not in node.children:
                        node.children[ch] = TrieNode()
                    node = node.children[ch]
                    node.weight = weight  # track largest weight
    
    def f(self, pref: str, suff: str) -> int:
        node = self.root

        # Search for suff + '{' + pref
        search = suff + '{' + pref
        
        for ch in search:
            if ch not in node.children:
                return -1
            node = node.children[ch]
        
        return node.weight    
    
wf = WordFilter(["apple"])
print(wf.f("a", "e"))    # 0
print(wf.f("ap", "le"))  # 0
print(wf.f("b", "e"))    # -1
