"""You are given a 0-indexed string array words.

Let's define a boolean function isPrefixAndSuffix that takes two strings, str1 and str2:

    isPrefixAndSuffix(str1, str2) returns true if str1 is both a 

and a

    of str2, and false otherwise.

For example, isPrefixAndSuffix("aba", "ababa") is true because "aba" is a prefix of "ababa" and also a suffix, but isPrefixAndSuffix("abc", "abcd") is false.

Return an integer denoting the number of index pairs (i, j) such that i < j, and isPrefixAndSuffix(words[i], words[j]) is true."""

from collections import defaultdict


class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word, is_suffix=False):
        node = self.root
        matched_words = set()

        # Iterate over each character of the word
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]

            # If there's a previously inserted word ending here, collect it
            if 'end' in node:
                matched_words.add(node['end'])

        # Store the word at the end node (as is or reversed depending on role)
        node['end'] = word[::-1] if is_suffix else word
        # print(node['end'])
        return matched_words
    
    
def countPrefixSuffixPairs(words):
    word_count = defaultdict(int)
    prefix_trie = Trie()
    suffix_trie = Trie()
    index_pairs = 0
    
    for word in words:
        # Insert word into prefix trie and get words that are prefix of current word
        prefix_matches = prefix_trie.insert(word)
        
        # Insert word into suffix trie and get words that are suffix of current word
        suffix_matches = suffix_trie.insert(word[::-1], is_suffix=True)
        
        for matched_word in prefix_matches:
            if matched_word in suffix_matches:
                index_pairs += word_count[matched_word]
                
        word_count[word] += 1
        
    return index_pairs
        

        
# Example usage
words = ["a","aba","ababa","aa"]
print(countPrefixSuffixPairs(words))