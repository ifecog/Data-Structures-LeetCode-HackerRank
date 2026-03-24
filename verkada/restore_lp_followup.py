"""How would you handle IPv6?
An IPv6 address:

Consists of 8 groups (segments) separated by colons (:)

Each group contains 1 to 4 hexadecimal digits (0–9, a–f, A–F)

Leading zeros are allowed (e.g. 00ab is valid)

There are no decimal range limits like 255 — any 1–4 hex digits form a valid segment

Example:

2001:0db8:85a3:0000:0000:8a2e:0370:7334
"""

def restoreIPv6Address(s):
    res = []
    
    def is_valid_segment(segment):
        hex_digits = '0123456789abcdefABCDEF'
        # Must be 1 - 4 hex chars
        if not 1 <= len(segment) <= 4:
            return False
        
        if not all(ch in hex_digits for ch in segment):
            return False

        return True
    
    def backtrack(start, path):
        if len(path) == 8:
            if start == len(s):
                res.append(':'.join(path))
            return
        
        for length in range(1, 5):
            if start + length > len(s):
                break
            
            segment = s[start:start+length]
            
            if is_valid_segment(segment):
                path.append(segment)
                backtrack(start + length, path)
                path.pop()
                
    backtrack(0, [])
    return res


# Example usage
s = "20010db885a3000000008a2e03707334"
print(restoreIPv6Address(s)[:9])