class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
    

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        
    def search(self, word: str) -> bool:
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end
    
    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return True
    
    
# Create a new Trie
trie = Trie()

# Insert some words into the Trie
trie.insert("apple")
trie.insert("app")
trie.insert("banana")

# Search for words in the Trie
print(trie.search("apple"))   # True
print(trie.search("app"))      # True
print(trie.search("banana"))   # True
print(trie.search("ban"))       # False

# Check for prefixes in the Trie
print(trie.starts_with("app"))  # True
print(trie.starts_with("ban"))  # True
print(trie.starts_with("ora"))  # False