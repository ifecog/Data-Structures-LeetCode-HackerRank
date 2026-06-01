"""Design a data structure that supports adding new words and finding if a string matches any previously added string.

Implement the WordDictionary class:

WordDictionary() Initializes the object.
void addWord(word) Adds word to the data structure, it can be matched later.
bool search(word) Returns true if there is any string in the data structure that matches word or false otherwise. word may contain dots '.' where dots can be matched with any letter."""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def addWord(self, word: str):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        
    def search(self, word: str):
        def dfs(index, node):
            if index == len(word):
                return node.is_end
            
            char = word[index]
            
            if char == '.':
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            
            else:
                if char not in node.children:
                    return False
                return dfs(index + 1, node.children[char])
            
        return dfs(0, self.root)
            
            
# Example usage
word_dict = Trie()

# Add words
word_dict.addWord("bad")
word_dict.addWord("dad")
word_dict.addWord("mad")

# Search
print(word_dict.search("pad"))  # False
print(word_dict.search("bad"))  # True
print(word_dict.search(".ad"))  # True (matches bad, dad, mad)
print(word_dict.search("b.."))  # True (matches bad)