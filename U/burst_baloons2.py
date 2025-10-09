"""Bowling is a sport in which a player rolls a bowling ball towards a group of pins, the target being to knock down the pins at the end of a lane. In this challenge, the rules of the game are slightly modified. Now, there are n number of pins, n is even, and the pins are arranged in a horizontal line instead of a triangular formation. ith pin has number arr[i] on it. In each throw you have to knock down exactly two consecutive pins. Once you knock down pins at positions i and i+1, those present at i-1 and i+2 will become adjacent. And you'll get arr[i-1]*arr[i]*arr[i+1]*arr[i+2] points for knocking ith and i+1th pins down. If i-1 or i+2 goes out of bounds, assume that there is a pin with number 1 on it at that position.

Find out the maximum number of points one can get when played wisely. Since the answer can be large, return answer modulo 1e9 + 7 as output. solve this variation of the burst balloon problem"""

def maxBowlingPoints(nums):
    MOD = 10**9 + 7
    
    n = len(nums)
    if n % 2 != 0:
        return 0
        
    nums = [1] + nums + [1]
    memo = {}
    
    def solve(left, right):
        if (left, right) in memo:
            return memo[(left, right)]
        if right < left:
            return 0
        
        max_points = 0
        for i in range(left, right):
            if i + 1 <= right:
                current_points = nums[left - 1] * nums[i] * nums[i + 1] * nums[right + 1]
                left_score = solve(left, i - 1)
                right_score = solve(i + 2, right)
                total_points = (
                    current_points + left_score + right_score
                ) % MOD
                max_points = max(max_points, total_points)
        
        memo[(left, right)] = max_points
        return max_points
    
    return solve(1, n)

arr = [2, 3, 5, 4]
print(maxBowlingPoints(arr))