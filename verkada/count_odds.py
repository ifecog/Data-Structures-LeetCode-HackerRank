"""Given two non-negative integers low and high. Return the count of odd numbers between low and high (inclusive)."""

def countOdds(low, high):
    total = high - low + 1
    if total % 2 == 0:
        return total // 2
    
    return total // 2 + (1 if low % 2 == 1 else 0)
    
# Example usage
print(countOdds(3, 7))