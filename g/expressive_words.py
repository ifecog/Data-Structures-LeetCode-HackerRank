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
            len_s = 1
            while i + 1 < m and s[i] == s[i + 1]:
                i += 1
                len_s += 1
                
            # Count consecutive same characters in word
            len_w = 1
            while j + 1 < n and word[j] == word[j + 1]:
                j += 1
                len_w += 1
                
            # Check stretchy conditions:
            # 1. Can't shrink (s_count < w_count)
            # 2. Can only stretch if s_count >= 3 whens_count > w_count
            if len_s < len_w or (len_s > len_w and len_s < 3):
                return False
                
            i += 1
            j += 1
            
        # Both pointers must reach the end
        return i == m and j == n
        
    return sum(is_stretchy(word) for word in words)

s = "heeellooo"
words = ["hello", "hi", "helo"]
print(expressiveWords(s, words))