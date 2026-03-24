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
            # Combine word with separator to support suffix + prefix queries
            full = word + '{' + word
            n = len(word)
            
            # Insert all suffixes of the word into the trie
            for i in range(n + 1):
                node = self.root
                node.weight = weight
                
                for ch in full[i:]:
                    if ch not in node.children:
                        node.children[ch] = TrieNode()
                    node = node.children[ch]
                    node.weight = weight # upsdate weight along the path
                    
    def f(self, pref, suff):
        node = self.root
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
