"""
527. Word Abbreviation

Given an array of n distinct non-empty strings, you need to generate minimal possible abbreviations for every word following rules below.

    Begin with the first character and then the number of characters abbreviated, which followed by the last character.
    If there are any conflict, that is more than one words share the same abbreviation, a longer prefix is used instead of only the first character until making the map from word to abbreviation become unique. In other words, a final abbreviation cannot map to more than one original words.
    If the abbreviation doesn't make the word shorter, then keep it as original.

Example:

Input: ["like", "god", "internal", "me", "internet", "interval", "intension", "face", "intrusion"]
Output: ["l2e","god","internal","me","i6t","interval","inte4n","f2e","intr4n"]

Note:

    Both n and the length of each word will not exceed 400.
    The length of each word is greater than 1.
    The words consist of lowercase English letters only.
    The return answers should be in the same order as the original array.
"""
from collections import defaultdict

def abbreviate(word, prefix_len):
    if len(word) - prefix_len <= 2:
        return word
    return word[:prefix_len] + str(len(word) - prefix_len - 1) + word[-1]


def wordsAbbreviation(words):
    n = len(words)
    result = [''] * n
    prefix_lens = [1] * n
    
    while True:
        abbr_map = defaultdict(list)
        
        # Step1: Build the abbreviation map
        for i in range(n):
            if result[i]: # Already finalized
                continue
            
            abbr = abbreviate(words[i], prefix_lens[i])
            abbr_map[abbr].append(i)
            
        # Step2: Resolve conflicts
        updated = False
        for abbr, indices in abbr_map.items():
            if len(indices) == 1:
                result[indices[0]] = abbr
            else:
                # Conflict -> increase prefix length for all
                for idx in indices:
                    prefix_lens[idx] += 1
                updated = True
                
        if not updated:
            break
        
    return result
    

# Example usage
words = ["like", "god", "internal", "me", "internet", "interval", "intension", "face", "intrusion"]
print(wordsAbbreviation(words))
