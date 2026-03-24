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
    
    # Store all similar pairs
    similar_pairs = set()
    for x, y in similarPairs:
        similar_pairs.add((x, y))
        similar_pairs.add((y, x))
        
    for w1, w2 in zip(sentence1, sentence2):
        if w1 == w2: # a word is always similar to itself
            continue
        
        if (w1, w2) not in similar_pairs:
            return False
    
    return True


sentence1 = ["I", "am", "happy"]
sentence2 = ["I", "am", "joyful"]
similarPairs = [["happy", "joyful"]]
print(areSentencesSimilar(sentence1, sentence2, similarPairs))