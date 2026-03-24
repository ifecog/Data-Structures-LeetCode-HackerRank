"""You are given a string s of lowercase English letters and an integer array shifts of the same length.

Call the shift() of a letter, the next letter in the alphabet, (wrapping around so that 'z' becomes 'a').

    For example, shift('a') = 'b', shift('t') = 'u', and shift('z') = 'a'.

Now for each shifts[i] = x, we want to shift the first i + 1 letters of s, x times.

Return the final string after all such shifts to s are applied."""

def shiftingLetters(s, shifts):
    s = list(s)
    n = len(s)
    
    total_shift = 0
    
    for i in range(n - 1, -1, -1):
        total_shift = (total_shift + shifts[i]) % 26
        new_char = chr(
            (ord(s[i]) - ord('a') + total_shift) % 26 + ord('a')
        )
        s[i] = new_char
        
    return ''.join(s)

S = "abc"
shifts = [3,5,9]
print(shiftingLetters(S, shifts))