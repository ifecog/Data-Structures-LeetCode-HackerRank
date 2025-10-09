"""
Given a sentence, need to calculate the absolute difference of vowels and consonants for each word and return a list of strings sorted in the context of whose difference is the lowest. If two words have same difference, return the lexicographically smaller one first.
"""

def sortWordsByDifference(sentence):
    def countVowelsAndConsonants(word):
        vowels = set('aeiouAEIOU')
        vowel_count, consonant_count = 0, 0
    
        for ch in word:
            if ch in vowels:
                vowel_count += 1
            elif ch.isalpha():
                consonant_count += 1

        return vowel_count, consonant_count

    words = sentence.split()
    word_differences = []
    
    for word in words:
        vowel_count, consonant_count = countVowelsAndConsonants(word)
        diff = abs(vowel_count - consonant_count)
        word_differences.append((diff, word))
    
    # Sort by difference and then lexicographically
    word_differences.sort(key=lambda i: (i[0], i[1]))
    
    sorted_words = [word for _, word in word_differences]
    
    return sorted_words

# Example usage
sentence = "hello world this is a test"
result = sortWordsByDifference(sentence)
print(result)