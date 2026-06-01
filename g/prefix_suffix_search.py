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
        # Search for suff + '{' + pref
        search = suff + '{' + pref
        node = self.root
        
        for ch in search:
            if ch not in node.children:
                return -1
            node = node.children[ch]
        
        return node.weight    
    
wf = WordFilter(["apple"])
print(wf.f("a", "e"))    # 0
print(wf.f("ap", "le"))  # 0
print(wf.f("b", "e"))    # -1
