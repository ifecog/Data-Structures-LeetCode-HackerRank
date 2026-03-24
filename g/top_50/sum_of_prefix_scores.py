"""You are given an array words of size n consisting of non-empty strings.

We define the score of a string term as the number of strings words[i] such that term is a prefix of words[i].

For example, if words = ["a", "ab", "abc", "cab"], then the score of "ab" is 2, since "ab" is a prefix of both "ab" and "abc".
Return an array answer of size n where answer[i] is the sum of scores of every non-empty prefix of words[i].

Note that a string is considered as a prefix of itself."""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0
        
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            node.count += 1
        
    def prefixScore(self, word):
        node = self.root
        total = 0
        for ch in word:
            node = node.children[ch]
            total += node.count
        return total
        
def sumPrefixScores(words):
    trie = Trie()
    for word in words:
        trie.insert(word)
        
    res = [0] * len(words)
    for i, word in enumerate(words):
        res[i] = trie.prefixScore(word)
    
    return res
        
words = ["abc","ab","bc","b"]
print(sumPrefixScores(words))