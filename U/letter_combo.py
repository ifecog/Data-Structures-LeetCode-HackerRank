"""Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters."""

def letterCombinations(digits):
    if not digits:
        return []
    
    # Mapping of digits to corresponding letters on a phone keypad
    phone_map = {
        '2': 'abc',
        '3': 'def',
        '4': 'ghi',
        '5': 'jkl',
        '6': 'mno',
        '7': 'pqrs',
        '8': 'tuv',
        '9': 'wxyz'
    }

    result = []
    
    def backtrack(partial_combination, next_digits):
        # Base Case: If there are no more digts to process
        if not next_digits:
            result.append(partial_combination)
        else:
            # Get the first digit and iterate over its possible letters
            for letter in phone_map[next_digits[0]]:
                # Append the current letter and recurse for the rest of the digit
                backtrack(partial_combination + letter, next_digits[1:])
    
    backtrack('', digits)
    
    return result

# Example usage
digits = "23"
print(letterCombinations(digits))


# from collections import deque

# def letter_combinations(digits):
#     if not digits:
#         return []
    
#     phone_map = {
#         '2': 'abc',
#         '3': 'def',
#         '4': 'ghi',
#         '5': 'jkl',
#         '6': 'mno',
#         '7': 'pqrs',
#         '8': 'tuv',
#         '9': 'wxyz'
#     }

#     queue = deque([''])
    
#     for digit in digits:
#         for _ in range(len(queue)):
#             combination = queue.popleft()
            
#             for letter in phone_map[digit]:
#                 queue.append(combination + letter)
                
#     return list(queue)
