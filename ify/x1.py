# def closest_palindrome(n):
#     if n == '1':
#         return '0'
    
#     length = len(n)
#     candidates = set()
    
#     low = '9' * (length - 1) if length > 1 else '0'
#     high = '1' + '0' * (length - 1) + '1'
    
#     candidates.add(low)
#     candidates.add(high)
    
#     prefix = int(n[:(length + 1) // 2])
#     print(str(prefix))
    
#     for diff in [-1, 0, 1]:
#         new_prefix = str(prefix + diff)
        
#         if length % 2 == 1:
#             candidate = new_prefix + new_prefix[-2::-1]
#         else:
#             candidate = new_prefix + new_prefix[::-1]
#         candidates.add(candidate)
        
#     candidates.discard(n)
#     print(candidates)
    
#     return min(candidates, key=lambda i: (abs(int(i) - int(n)), int(i)))
    

# # Example usage:
# n = "12345"
# output = closest_palindrome(n)
# print(output)



# def is_palindrome(s):
#     return s == s[::-1]

# # Example usage
# a = 'etate'
# print(is_palindrome(a))


def palindrome(n):
    while True:
        n = str(n)
        if n == n[::-1]:
            return n
        else:
            n = int(n)
            n += 1


# Example usage
number = 565372
print(palindrome(number))