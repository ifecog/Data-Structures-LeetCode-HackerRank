"""we have a dictionary of words and a function which gives hash of these words and another function which gives score=sum of diff of adjacent characters in a string and implement another function which gives the anagram of the given word with highest score.
Hash of all anagrams is same."""
from collections import defaultdict

class AnagramFinder:
    def __init__(self, dictionary):
        self.groups = defaultdict(list)
        self.best_per_hash = {}
        
        # Build hash groups
        for word in dictionary:
            h = self.get_hash(word)
            self.groups[h].append(word)
        
        # Precompute best scoring word per hash
        for h, words in self.groups.items():
            best_word = max(words, key=self.get_score)
            self.best_per_hash[h] = best_word
    
    def get_hash(self, word):
        return ''.join(sorted(word)) # -> klogk
    
    def get_score(self, word):
        total = 0
        for i in range(1, len(word)):
            total += abs(ord(word[i]) - ord(word[i-1]))
        return total
    
    def getBestAnagram(self, word):
        h = self.get_hash(word)
        return self.best_per_hash.get(h, None)
    
    def getCount(self, word):
        h = self.get_hash(word)
        return len(self.groups.get(h, []))


dictionary = ["abc", "bca", "cab", "xyz", "zyx"]
finder = AnagramFinder(dictionary)
print(finder.getBestAnagram("cba"))
print(finder.getCount("cba"))