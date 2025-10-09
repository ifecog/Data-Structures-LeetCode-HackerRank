from collections import Counter, defaultdict, deque, OrderedDict
from functools import lru_cache
import bisect, random, math, heapq


def calculate(s):
    def helper(it):
        num = 0
        sign = '+'
        stack = []
        
        while it[0] < len(s):
            c = s[it[0]]
            
            if c.isdigit():
                num = num * 10 + int(c)
            
            if c == '(':
                it[0] += 1
                num = helper(it)
            
            if c in '+-*/)' or it[0] == len(s) - 1:
                if sign == '+':
                    stack.append(num)
                elif sign == '-':
                    stack.append(-num)
                elif sign == '*':
                    stack.append(stack.pop() * num)
                elif sign == '/':
                    prev = stack.pop()
                    stack.append(int(prev / num))
                num = 0
                sign = c
            
            if c == ')':
                break
            
            it[0] += 1
        
        return sum(stack)
    
    return helper([0])


# Example usage
s = "2*(5+5*2)/3+(6/2+8)"
print(calculate(s)) 