"""Given a rows x cols screen and a sentence represented as a list of strings, return the number of times the given sentence can be fitted on the screen.

The order of words in the sentence must remain unchanged, and a word cannot be split into two lines. A single space must separate two consecutive words in a line."""


def wordsTyping(sentence, rows, cols):
    # 1. Create a repeating unit with spaces: "abc de f "
    # The trailing space is vital to handle word separation between rows
    s = ' '.join(sentence) + ' '
    start = 0
    n = len(s)
    
    for _ in range(rows):
        # 2. Assume we can fit 'cols' characters in this row
        start += cols
        
        # 3. Check where the row ends in our infinite string:
        # Case A: We landed exactly on a space.
        # This means the row fits perfectly. We just need to skip 
        # that space to start the next row with a word.
        if s[start % n] == ' ':
            start += 1
        else:
            # Case B: We landed in the middle of a word.
            # We must backtrack 'start' until we find the space 
            # preceding the broken word, effectively moving the 
            # broken word to the next line.
            while start > 0 and s[(start-1) % n] != ' ':
                start -= 1
                
    # 4. Total characters used / Length of one full sentence unit
    # (The return must be OUTSIDE the loop)
    return start // n



sentence = ["hello","world"]
rows = 2
cols = 8
print(wordsTyping(sentence, rows, cols))