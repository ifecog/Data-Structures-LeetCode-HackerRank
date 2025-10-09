"""You are given an integer array cards of length 4. You have four cards, each containing a number in the range [1, 9]. You should arrange the numbers on these cards in a mathematical expression using the operators ['+', '-', '*', '/'] and the parentheses '(' and ')' to get the value 24.

You are restricted with the following rules:

    The division operator '/' represents real division, not integer division.
        For example, 4 / (1 - 2 / 3) = 4 / (1 / 3) = 12.
    Every operation done is between two numbers. In particular, we cannot use '-' as a unary operator.
        For example, if cards = [1, 1, 1, 1], the expression "-1 - 1 - 1 - 1" is not allowed.
    You cannot concatenate numbers together
        For example, if cards = [1, 2, 1, 2], the expression "12 + 12" is not valid.

Return true if you can get such expression that evaluates to 24, and false otherwise."""

def judgePoint24(cards):
    import itertools  # Needed to generate permutations of input cards

    def solve(nums):
        # Base case: if there's only one number, check if it's close to 24
        if len(nums) == 1:
            return abs(nums[0] - 24) < 1e-6  # Using epsilon to handle floating point precision

        # Try every pair of numbers (i, j) from nums
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i == j:
                    continue  # Skip using the same index twice

                # Get the remaining numbers after removing i and j
                rest = [nums[k] for k in range(len(nums)) if k != i and k != j]

                # Try each operation with nums[i] and nums[j]
                for op in ['+', '-', '*', '/']:
                    # Avoid divide-by-zero
                    if op == '/' and nums[j] == 0:
                        continue

                    # Apply the chosen operation
                    if op == '+':
                        val = nums[i] + nums[j]
                    elif op == '-':
                        val = nums[i] - nums[j]
                    elif op == '*':
                        val = nums[i] * nums[j]
                    elif op == '/':
                        val = nums[i] / nums[j]

                    # Recurse with the result and remaining numbers
                    if solve(rest + [val]):
                        return True  # If any path leads to 24, return True

        return False  # If no combination leads to 24, return False

    # Try all permutations of the 4 cards since the order can affect the result
    for perm in itertools.permutations(cards):
        # Convert each number to float to handle division properly
        if solve([float(x) for x in perm]):
            return True

    return False


cards = [4,1,8,7]
print(judgePoint24(cards))