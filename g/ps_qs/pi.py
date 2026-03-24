"""You are given pi in form of a string e.g. pi = "314159265359"
You have to return a list of indexes where i = pi[i]

consider 1 based indexes.
for multi digit indexes this is the matching criteria.
i = 456 and pi[454] = '4' pi[455] = '5' pi[456] = '6'
string length can go upto 10^6"""

def find_matching_indices(pi: str):
    n = len(pi)
    result = []

    # We use 1-based indexing as required by the problem
    # So i goes from 1 to n (inclusive)
    for i in range(1, n + 1):
        # Convert current index to string
        # Example: i = 456 → s_i = "456"
        s_i = str(i)

        # Number of digits in i
        d = len(s_i)

        # We want to check if the last 'd' characters ending at position i
        # match the string representation of i
        # Make sure i is large enough to hold d digits
        if i >= d:
            # Extract substring ending at position i
            substring = pi[i - d:i]

            # If substring matches the digits of i,
            # then this index satisfies the condition
            if substring == s_i:
                result.append(i)

    # Return all matching indices
    return result


pi = "314159265359"
print(find_matching_indices(pi))