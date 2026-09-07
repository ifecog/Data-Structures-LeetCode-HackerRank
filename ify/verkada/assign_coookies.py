"""Assume you are an awesome parent and want to give your children some cookies. But, you should give each child at most one cookie.

Each child i has a greed factor g[i], which is the minimum size of a cookie that the child will be content with; and each cookie j has a size s[j]. If s[j] >= g[i], we can assign the cookie j to the child i, and the child i will be content. Your goal is to maximize the number of your content children and output the maximum number."""

def findContentChildren(g, s):
    g.sort()
    s.sort()
    
    i = 0 # pointer for children: least greedy -> most greedy
    j = 0 # pointer for cookies: smallest -> largest
    
    while i < len(g) and j < len(s):
        if s[j] >= g[i]: # satisfaction: match and move to the next
            i += 1
            j += 1
        else:
            j += 1
    
    return i


# Example usage
g = [1,2,3]
s = [1,1]
print(findContentChildren(g, s))