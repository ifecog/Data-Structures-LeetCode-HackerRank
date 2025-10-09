"""A valid IP address consists of exactly four integers separated by single dots. Each integer is between 0 and 255 (inclusive) and cannot have leading zeros.

For example, "0.1.2.201" and "192.168.1.1" are valid IP addresses, but "0.011.255.245", "192.168.1.312" and "192.168@1.1" are invalid IP addresses.
Given a string s containing only digits, return all possible valid IP addresses that can be formed by inserting dots into s. You are not allowed to reorder or remove any digits in s. You may return the valid IP addresses in any order."""

def restoreIPAddresses(s):
    res = []
    
    def backtrack(start, path):
        # If we already have 4 parts and consume
        if len(path) == 4:
            if start == len(s):
                res.append('.'.join(path))
            return
        
        for length in range(1, 4):
            if start + length > len(s):
                break
            segment = s[start:start+length]
            
            # Leading zero not allowed unless segment is '0'
            if segment[0] == '0' and length > 1:
                continue
            
            # Value must be <= 255
            if int(segment) > 255:
                continue
            
            # Choose this segment
            path.append(segment)
            backtrack(start + length, path)
            path.pop()
            
    backtrack(0, [])
    return res


# Example usage
s = "25525511135"
print(restoreIPAddresses(s))