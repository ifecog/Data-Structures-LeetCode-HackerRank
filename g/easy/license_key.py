"""You are given a license key represented as a string s that consists of only alphanumeric characters and dashes. The string is separated into n + 1 groups by n dashes. You are also given an integer k.

We want to reformat the string s such that each group contains exactly k characters, except for the first group, which could be shorter than k but still must contain at least one character. Furthermore, there must be a dash inserted between two groups, and you should convert all lowercase letters to uppercase.

Return the reformatted license key."""

def licenseKeyFormatting(s: str, k: int) -> str:
    # Remove dashes and convert to uppercase
    cleaned = s.replace('-', '').upper()
    print(cleaned)
    
    # Result groups
    groups = []
    
    # Process string from right to left in chunks of size k
    n = len(cleaned)
    while n > 0:
        groups.append(cleaned[max(0, n - k):n])
        n -= k
    
    # Reverse to restore correct order and join with dashes
    return '-'.join(reversed(groups))

s = "5F3Z-2e-9-w"
k = 4
print(licenseKeyFormatting(s, k))