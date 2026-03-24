"""Given a string num that contains only digits and an integer target, return all possibilities to insert the binary operators '+', '-', and/or '*' between the digits of num so that the resultant expression evaluates to the target value.

Note that operands in the returned expressions should not contain leading zeros.

Note that a number can contain multiple digits."""

def addOperators(num, target):
    res = []
    
    def backtrack(index, path, value, last):
        # Base case
        if index == len(num):
            if value == target:
                res.append(path)
            return
        
        for i in range(index, len(num)):
            # Avoid leading zeros
            if i != index and num[index] == '0':
                break
            
            curr_str = num[index:i+1]
            curr_num = int(curr_str)
            
            if index == 0:
                # First number: start of expression
                backtrack(i+1, curr_str, curr_num, curr_num)
                
            else:
                # Addition
                backtrack(i+1, path + '+' + curr_str, value + curr_num, curr_num)
                
                # Subtraction
                backtrack(i+1, path + '-' + curr_str, value - curr_num, -curr_num)
                
                # Multiplication
                backtrack(
                    i+1,
                    path + '*' + curr_str,
                    (value - last) + (last * curr_num),
                    last * curr_num
                )
                          
                
    backtrack(0, '', 0, 0)
    return res

# Example usage
num = "123"
target = 6
print(addOperators(num, target))