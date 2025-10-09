"""Given an array of strings strs, group the anagrams together. You can return the answer in any order.

    An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.

    Args:
        strs (string): an array of strings
    """
# def group_anagrams(strs):
#     anagrams = {}
    
#     for word in strs:
#         sorted_word = ''.join(sorted(word))
        
#         if sorted_word in anagrams:
#             anagrams[sorted_word].append(word)
#         else:
#             anagrams[sorted_word] = [word]
    
#     return list(anagrams.values())
    
    
# # Example usage:
# strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
# result = group_anagrams(strs)
# print(result)

"""You are given a 0-indexed string array words, where words[i] consists of lowercase English letters.

    In one operation, select any index i such that 0 < i < words.length and words[i - 1] and words[i] are anagrams, and delete words[i] from words. Keep performing this operation as long as you can select an index that satisfies the conditions.

    Return words after performing all operations. It can be shown that selecting the indices for each operation in any arbitrary order will lead to the same result.

    An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase using all the original letters exactly once. For example, "dacb" is an anagram of "abdc"."""
# def remove_anagrams(words):
#     non_anagrams = []
    
#     for i, word in enumerate(words):
#         if i == 0 or sorted(word) != sorted(words[i - 1]):
#             non_anagrams.append(word)    
    
#     return non_anagrams

# # Example usage:
# words = ["dacb", "abdc", "abc", "cba"]
# result = remove_anagrams(words)
# print(result)

"""Given 2 strings s1 and s2, return true of s2 contains a permutation of s1, or False otherwise.
    In other words, return true if one of s1's permutations is the substring of s2.

    Args:
        s1 (string): a string of characters
        s2 (string): a string of characters
"""
# from collections import Counter
# def check_permutations(s1, s2):
#     len_s1, len_s2 = len(s1), len(s2)
#     if len_s2 < len(s1):
#         return False
    
#     s1_counter = Counter(s1)
#     window_counter = Counter(s[:len_s1])
    
#     if s1_counter == window_counter:
#         return True
    
#     for i in range(len_s1, len_s2):
#         window_counter[s[i]] += 1
        
#         if window_counter[s[i - len_s1]] == 1:
#             del window_counter[s[i - len_s1]]
#         else:
#             window_counter[s[i - len_s1]] -= 1
        
#         if window_counter == s1_counter:
#             return True
    
#     return False


"""given 2 strings s and p, return an array of all the start indices of p's anagrams in s

    Args:
        s (string): a string variable
        p (_type_): a string variable
    """

# def find_anagrams(s, p):
#     len_s, len_p = len(s), len(p)
    
#     result = []
    
#     if len_s < len_p:
#         return result
    
#     p_counter, win_counter = Counter(p), Counter(s[:len_p])
    
#     if p_counter == win_counter:
#         result.append(0)
        
#     for i in range(len_p, len_s):
#         win_counter[s[i]] += 1
        
#         if win_counter[s[i - len_p]] == 1:
#             del win_counter[s[i - len_p]]
#         else:
#             win_counter[s[i - len_p]] -= 1
            
#         if win_counter == p_counter:
#             result.append(i - len_p + 1)
    
#     return result

# # Example usage
# s = "cbaebabacdcab"
# p = "abc"
# result = find_anagrams(s, p)
# print(result) 

# # Example usage
# s = "cbaebabacdcab"
# p = "abc"
# result = find_anagrams(s, p)
# print(result) 

# def are_anagrams(s1, s2):
#     # sorted_s1 = ''.join(sorted(s1))
#     # sorted_s2 = ''.join(sorted(s2)) 
    
#     # return sorted_s1 == sorted_s2
    
#     return sorted(s1) == sorted(s2)
        

# # Example usage:
# a = 'george'
# b = 'rogege'
# print(are_anagrams(a, b))



# def is_palindrome(s):
#     return s == s[::-1]

# # Example usage
# a = 'etate'
# print(is_palindrome(a))

