"""There are several cards arranged in a row, and each card has an associated number of points. The points are given in the integer array cardPoints.

In one step, you can take one card from the beginning or from the end of the row. You have to take exactly k cards.

Your score is the sum of the points of the cards you have taken.

Given the integer array cardPoints and the integer k, return the maximum score you can obtain."""

def maxScore(cardPoints, k):
    n = len(cardPoints)
    window_size = n - k # Size of the subarray we will not take
    total = sum(cardPoints)
    
    # Sum of the first window
    current_sum = sum(cardPoints[:window_size])
    min_subarray_sum = current_sum
    
    # Slide the windlow over the array
    for i in range(window_size, n):
        # Slide the window right by 1
        current_sum += cardPoints[i] - cardPoints[i - window_size]
        min_subarray_sum = min(min_subarray_sum, current_sum)
        
    return total - min_subarray_sum


# Example usage
cardPoints = [1,2,3,4,5,6,1]
k = 3
print(maxScore(cardPoints, k))