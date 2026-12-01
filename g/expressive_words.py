"""Sometimes people repeat letters to represent extra feeling. For example:

"hello" -> "heeellooo"
"hi" -> "hiiii"
In these strings like "heeellooo", we have groups of adjacent letters that are all the same: "h", "eee", "ll", "ooo".

You are given a string s and an array of query strings words. A query word is stretchy if it can be made to be equal to s by any number of applications of the following extension operation: choose a group consisting of characters c, and add some number of characters c to the group so that the size of the group is three or more.

For example, starting with "hello", we could do an extension on the group "o" to get "hellooo", but we cannot get "helloo" since the group "oo" has a size less than three. Also, we could do another extension like "ll" -> "lllll" to get "helllllooo". If s = "helllllooo", then the query word "hello" would be stretchy because of these two extension operations: query = "hello" -> "hellooo" -> "helllllooo" = s.
Return the number of query strings that are stretchy."""

def expressiveWords(s: str, words: list[str]) -> int:
    def is_stretchy(word):
        """Check if word can be stretched to match s"""
        i, j = 0, 0  # i for s, j for word
        m, n = len(s), len(word)
            
        while i < m and j < n:
            # Characters must match
            if s[i] != word[j]:
                return False
                
            # Count consecutive same characters in s
            start_i = i
            while i < m and (s[i] == s[start_i]):
                i += 1
            len_s = i - start_i
                
            # Count consecutive same characters in word
            start_j = j
            while j < n and (word[j] == word[start_j]):
                j += 1
            len_w = j - start_j
                
            # Check stretchy conditions:
            # 1. Can't shrink (s_count < w_count)
            # 2. Can only stretch if s_count >= 3 when s_count > w_count
            if len_s < len_w or (len_s > len_w and len_s < 3):
                return False

        # Both pointers must reach the end
        return i == m and j == n
        
    return sum(is_stretchy(word) for word in words)

s = "heeellooo"
words = ["hello", "hi", "helo"]
print(expressiveWords(s, words))


def expressiveWordsWildcard(s: str, words: list[str]) -> int:
    def is_stretchy(word):
        i = j = 0
        m, n = len(s), len(word)
        
        while i < m and j < n:
            # Case 1: s[i] is wildcard
            if s[i] == "*":
                # Match a group in word
                start_j = j
                while j < n and (word[j] == word[start_j]):
                    j += 1
                len_w = j - start_j
                
                # Count wildcard group length
                start_i = i
                while i < m and (s[i] == "*"):
                    i += 1
                len_s = i - start_i
                
                # Same stretching rules apply
                if len_s < len_w or (len_s > len_w and len_s < 3):
                    return False
            
            # Case 2: normal character
            else:
                if s[i] != word[j]:
                    return False
                
                # Count group in s
                start_i = i
                while i < m and (s[i] == s[start_i]):
                    i += 1
                len_s = i - start_i
                
                # Count group in word
                start_j = j
                while j < n and (word[j] == word[start_j]):
                    j += 1
                len_w = j - start_j
                
                if len_s < len_w or (len_s > len_w and len_s < 3):
                    return False
        
        return i == m and j == n
    
    res = []
    for w in words:
        if is_stretchy(w):
            res.append(w)
    print(res)
    
    return sum(is_stretchy(word) for word in words)

s = "h*ll*"
words = ["hill", "hilly", "hello"]
print(expressiveWordsWildcard(s, words))


# def find_expressive_repeats(original, expressive):
#     i = j = 0
#     m, n = len(original), len(expressive)
#     result = []
    
#     while i < m and j < n:
#         if original[i] != expressive[j]:
#             return []
        
#         start_i = i
#         while i < m and original[i] == original[start_i]:
#             i += 1
#         len_original = i - start_i
        
#         start_j = j
#         while j < n and expressive[j] == expressive[start_j]:
#             j += 1
#         len_expressive = j - start_j
        
#         if len_expressive > len_original:
#             result.append([expressive[start_j], start_j + 1, j - 1])
    
#     return result


# # Example usage
# original = "Hello"
# expressive = "Heeeellooo"

# print(find_expressive_repeats(original, expressive))
# # Output: [['e', 2, 4], ['o', 8, 9]]