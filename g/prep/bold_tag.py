"""You are given a string s and an array of strings words.

You should add a closed pair of bold tag <b> and </b> to wrap the substrings in s that exist in words.

If two such substrings overlap, you should wrap them together with only one pair of closed bold-tag.
If two substrings wrapped by bold tags are consecutive, you should combine them.
Return s after adding the bold tags."""

def addBoldTag(s: str, words: list[str]) -> str:
    n = len(s)
    bold = [False] * n
    
    # Mark bold positions
    for word in words:
        start = s.find(word)
        while start != -1:
            for i in range(start, start + len(word)):
                bold[i] = True
            start = s.find(word, start + 1)
    
    res = []
    i = 0
    
    while i < n:
        if bold[i]:
            res.append('<b>')
            while i < n and bold[i]:
                res.append(s[i])
                i += 1
            res.append('</b>')
        else:
            res.append(s[i])
            i += 1
    
    return ''.join(res)

s = "aaabbb"
words = ["aa","b"]
print(addBoldTag(s, words))


class Trie:
    def __init__(self):
        self.root = TrieNode()
        
    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True
        
def addBoldTag(s: str, words: list[str]) -> str:
    n = len(s)
    bold = [False] * n
    
    trie = Trie()
    for word in words:
        trie.insert(word)
    
    # Traverse the string and match using trie
    for i in range(n):
        node = trie.root
        j = i
        
        # Try to match as far as possible from index i
        while j < n and s[j] in node.children:
            node = node.children[s[j]]
            
            # If we hit a word, mark the range [i, j]
            if node.is_word:
                for k in range(i, j + 1):
                    bold[k] = Trrue 
            
            j += 1