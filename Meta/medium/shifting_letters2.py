"""You are given a string s of lowercase English letters and a 2D integer array shifts where shifts[i] = [starti, endi, directioni]. For every i, shift the characters in s from the index starti to the index endi (inclusive) forward if directioni = 1, or shift the characters backward if directioni = 0.

Shifting a character forward means replacing it with the next letter in the alphabet (wrapping around so that 'z' becomes 'a'). Similarly, shifting a character backward means replacing it with the previous letter in the alphabet (wrapping around so that 'a' becomes 'z').

Return the final string after all such shifts to s are applied."""

def shiftingLetters(s, shifts):
    n = len(s)

    # Difference array of size n + 1
    # d[i] represents the net shift starting at index i
    d = [0] * (n + 1)

    # Apply each shift operation
    for i, j, v in shifts:
        # If v == 0, we shift backward (-1)
        # If v == 1, we shift forward (+1)
        if v == 0:
            v = -1

        # Start adding shift v at index i
        d[i] += v

        # Stop adding shift v after index j
        # (difference array technique)
        d[j + 1] -= v

    # Convert difference array into prefix sum
    # Now d[i] = total net shifts applied to s[i]
    for i in range(1, n + 1):
        d[i] += d[i - 1]

    # Build the final shifted string
    return ''.join(
        chr(
            ord('a') +                      # base character
            (ord(s[i]) - ord('a')           # convert char to 0–25
             + d[i]                          # apply total shift
             + 26) % 26                     # handle negative shifts safely
        )
        for i in range(n)
    )

            

s = "dztz"
shifts = [[0,0,0],[1,1,1]]
print(shiftingLetters(s, shifts))
