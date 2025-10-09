"""
418. Sentence Screen Fitting

Given a rows x cols screen and a sentence represented by a list of non-empty words, find how many times the given sentence can be fitted on the screen.

Note:

    A word cannot be split into two lines.
    The order of words in the sentence must remain unchanged.
    Two consecutive words in a line must be separated by a single space.
    Total words in the sentence won't exceed 100.
    Length of each word is greater than 0 and won't exceed 10.
    1 ≤ rows, cols ≤ 20,000.
"""

def wordsTyping(sentence, rows, cols):
    s = ' '.join(sentence) + ' '  # e.g., "hello world "
    length = len(s)
    pos = 0  # total characters fitted so far

    for _ in range(rows):
        pos += cols  # try to fit a full row
        if s[pos % length] == ' ':
            pos += 1  # next word starts
        else:
            # backtrack to avoid cutting word
            while pos > 0 and s[(pos - 1) % length] != ' ':
                pos -= 1

    return pos // length  # how many full times sentence fits

# Example usage
sentence = ['Hello', 'World']
row, col = 2, 8
print(wordsTyping(sentence, row, col))