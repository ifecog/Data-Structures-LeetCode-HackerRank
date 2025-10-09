"""An attendance record for a student can be represented as a string where each character signifies whether the student was absent, late, or present on that day. The record only contains the following three characters:

'A': Absent.
'L': Late.
'P': Present.
Any student is eligible for an attendance award if they meet both of the following criteria:

The student was absent ('A') for strictly fewer than 2 days total.
The student was never late ('L') for 3 or more consecutive days.
Given an integer n, return the number of possible attendance records of length n that make a student eligible for an attendance award. The answer may be very large, so return it modulo 109 + 7.

dp[i][j][k] = number of valid records of length i with j absences and k trailing Ls
"""

def checkRecord(n):
    MOD = (10 ** 9) + 7
    
    dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]
    dp[0][0][0] = 1 # Base Case: empty record is valid
    
    for i in range(n):
        for j in range(2):
            for k in range(3):
                if dp[i][j][k] == 0:
                    continue
                
                # Add 'P'
                dp[i + 1][j][0] = (dp[i + 1][j][0] + dp[i][j][k]) % MOD
                
                # Add 'A' only if j < 1
                if j < 1:
                    dp[i + 1][j + 1][0] = (dp[i + 1][j + 1][0] + dp[i][j][k]) % MOD
                    
                # Add 'L' only if k < 2
                if k < 2:
                    dp[i + 1][j][k + 1] = (dp[i + 1][j][k + 1] + dp[i][j][k]) % MOD
    
    return sum(dp[n][j][k] for j in range(2) for k in range(3)) % MOD


# Example usage
n = 2
print("Number of valid attendance records:", checkRecord(n))
                
                