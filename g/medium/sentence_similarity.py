"""We can represent a sentence as an array of words, for example, the sentence "I am happy with leetcode" can be represented as arr = ["I","am",happy","with","leetcode"].

Given two sentences sentence1 and sentence2 each represented as a string array and given an array of string pairs similarPairs where similarPairs[i] = [xi, yi] indicates that the two words xi and yi are similar.

Return true if sentence1 and sentence2 are similar, or false if they are not similar.

Two sentences are similar if:

They have the same length (i.e., the same number of words)
sentence1[i] and sentence2[i] are similar.
Notice that a word is always similar to itself, also notice that the similarity relation is not transitive. For example, if the words a and b are similar, and the words b and c are similar, a and c are not necessarily similar."""

def areSentencesSimilar(sentence1, sentence2, similarPairs):
    if len(sentence1) != len(sentence2):
        return False
    
    parent = {}
    
    def find(x):
        if x not in parent:
            parent[x] = x
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]
    
    def union(x, y):
        px, py = find(x), find(y)
        if px != py:
            parent[py] = px
    
    # Build union from similar pairs
    for u, v in similarPairs:
        union(u, v)
    
    print(parent)
        
    for w1, w2 in zip(sentence1, sentence2):
        if w1 == w2:
            continue
        
        # If roots differ, not similar
        if find(w1) != find(w2):
            return False
        
    return True

sentence1 = ["great", "acting", "skills"]
sentence2 = ["fine", "drama", "talent"]

similarPairs = [
    ["great", "good"],
    ["fine", "good"],
    ["acting", "drama"],
    ["skills", "talent"]
]

print(areSentencesSimilar(sentence1, sentence2, similarPairs))
