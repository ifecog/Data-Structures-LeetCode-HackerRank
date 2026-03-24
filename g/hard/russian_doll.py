"""You are given a 2D array of integers envelopes where envelopes[i] = [wi, hi] represents the width and the height of an envelope.

One envelope can fit into another if and only if both the width and height of one envelope are greater than the other envelope's width and height.

Return the maximum number of envelopes you can Russian doll (i.e., put one inside the other).

Note: You cannot rotate an envelope."""

import bisect

def maxEnvelopes(envelopes):
    if not envelopes:
        return 0
    
    # You dont want envelopes with the same width to be chained together so, if >= 2 envelopes have the same width, they would be sorted by descending heights
    envelopes.sort(key=lambda i: (i[0], -i[1]))
    
    # LIS on heights
    lis = []
    
    for _, h in envelopes:
        idx = bisect.bisect_left(lis, h)
        if idx == len(lis):
            lis.append(h)
        else:
            lis[idx] = h
    
    return len(lis)


envelopes = [[5,4],[6,4],[6,7],[2,3]]
print(maxEnvelopes(envelopes))