"""Given an array of strings words and a width maxWidth, format the text such that each line has exactly maxWidth characters and is fully (left and right) justified.

You should pack your words in a greedy approach; that is, pack as many words as you can in each line. Pad extra spaces ' ' when necessary so that each line has exactly maxWidth characters.

Extra spaces between words should be distributed as evenly as possible. If the number of spaces on a line does not divide evenly between words, the empty slots on the left will be assigned more spaces than the slots on the right.

For the last line of text, it should be left-justified, and no extra space is inserted between words.

Note:

    A word is defined as a character sequence consisting of non-space characters only.
    Each word's length is guaranteed to be greater than 0 and not exceed maxWidth.
    The input array words contains at least one word"""
    

def fullJustify(words, maxWidth):
    n = len(words)
    i = 0
    res = []
    
    while i < n:
        # Find words for this line
        j = i
        line_len = 0
        
        while j < n and line_len + len(words[j]) + (j - i) <= maxWidth:
            line_len += len(words[j])
            j += 1
        
        # Build line
        num_words = j - i
        num_spaces = maxWidth - line_len
        
        if j == n or num_words == 1:  # Last line or single word
            line = ' '.join(words[i:j])
            line += ' ' * (maxWidth - len(line))
        else:
            avg = num_spaces // (num_words - 1)
            extra = num_spaces % (num_words - 1)
            line = words[i]
            for k in range(i + 1, j):
                spaces = avg + (1 if k - i <= extra else 0)
                line += ' ' * spaces + words[k]
        
        res.append(line)
        i = j
    
    return res

        
words = ["This", "is", "an", "example", "of", "text", "justification."]
maxWidth = 16
for line in fullJustify(words, maxWidth):
    print(f'"{line}"')

        
        
"""📈 Time and Space Complexity:
Time Complexity: O(N * M)

N = number of words

M = average word length

Because we touch each word and each character at most once.

Space Complexity: O(N * M)

We build the final list of strings and use some temporary space."""