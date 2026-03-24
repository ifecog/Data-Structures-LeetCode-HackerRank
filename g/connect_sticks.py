"""You have some number of sticks with positive integer lengths. These lengths are given as an array sticks, where sticks[i] is the length of the ith stick.

You can connect any two sticks of lengths x and y into one stick by paying a cost of x + y. You must connect all the sticks until there is only one stick remaining.

Return the minimum cost of connecting all the given sticks into one stick in this way."""

import heapq

def connectSticks(sticks: list[int]) -> int:
    if len(sticks) <= 1:
        return 0
    
    heapq.heapify(sticks)
    total_cost = 0
    
    while len(sticks) > 1:
        # Get 2 smallest sticks
        first = heapq.heappop(sticks)
        second = heapq.heappop(sticks)
        
        # Connect them
        cost = first + second
        total_cost += cost
        
        # Put the newstick back into the heap
        heapq.heappush(sticks, cost)

    return total_cost

sticks = [2,4,3]
print(connectSticks(sticks))


class Trie:
    def __init__(self):
        self.root = {}
        
    def insert(self, word: str, is_suffix=False):
        node = self.root
        matched_words = set()
        
        for ch in word:
            if ch not in node:
                node[ch] = {}
            node = node[ch]
            
            if 'end' in node:
                matched_words.add(node['end'])
        
        node['end'] = word[::-1] if is_suffix else word
        
        return matched_words


from collections import defaultdict

def countPrefixSuffixPairs(words):
    word_count = defaultdict(int)
    prefix_trie = Trie()
    suffix_trie = Trie()
    index_pairs = 0
    
    for word in words:
        prefix_matches = prefix_trie.insert(word)
        suffix_matches = suffix_trie.insert(word[::-1], is_suffix=True)
        
        for matched_word in prefix_matches:
            if matched_word in suffix_matches:
                index_pairs += word_count[matched_word]
        
        word_count[word] += 1
    
    return index_pairs


words = ["a", "ab", "aba", "ababa"]
print(countPrefixSuffixPairs(words))