"""Given a string s that contains parentheses and letters, remove the minimum number of invalid parentheses to make the input string valid.

Return a list of unique strings that are valid with the minimum number of removals. You may return the answer in any order."""


from collections import deque


def removeInvalidParentheses(s):
    def is_valid(st):
        balance = 0
        for ch in st:
            if ch == '(':
                balance += 1
            elif ch == ')':
                balance -= 1            
            if balance < 0:
                return False        
        return balance == 0
    
    res = []
    visited = {s}
    queue = deque([s])
    found_valid = False
    
    while queue:
        curr = queue.popleft()
        
        # If valid, record it and dont generate deeper strings
        if is_valid(curr):
            res.append(curr)
            found_valid = True
        
        if found_valid:
            continue
        
        # Generate next level by removing one parenthesis at each position
        for i in range(len(curr)):
            if curr[i] not in '()':
                continue
            
            new_str = curr[:i] + curr[i+1:]
            if new_str not in visited:
                visited.add(new_str)
                queue.append(new_str)
    
    return res


print(removeInvalidParentheses("()())()"))
# Output: ["()()()", "(())()"]

# print(removeInvalidParentheses("(a)())()"))
# # Output: ["(a)()()", "(a())()"]

# print(removeInvalidParentheses(")("))
# Output: [""]


def minSwaps(s):
    balance = 0
    for ch in s:
        if ch == "[":
            balance += 1
        elif balance > 0:
            balance -= 1
    
    return (balance + 1) // 2


s = "]]][[["
print(minSwaps(s))


def minAddtoMakeValid(s):
    balance = 0
    additions = 0
    
    for ch in s:
        if ch == "(":
            balance += 1
        else:
            if balance > 0:
                balance -= 1
            else:
                additions += 1
    
    return additions + balance