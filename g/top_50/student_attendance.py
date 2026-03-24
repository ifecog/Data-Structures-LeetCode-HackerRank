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

def checkRecord(n: int) -> int:
    MOD = 10**9 + 7

    # dp[i][j][k]:
    # i = length of record
    # j = number of 'A's used (0 or 1)
    # k = number of trailing 'L's (0, 1, or 2)
    dp = [[[0] * 3 for _ in range(2)] for _ in range(n + 1)]

    # Base case: empty record
    dp[0][0][0] = 1

    for i in range(n):
        for j in range(2):
            for k in range(3):
                if dp[i][j][k] == 0:
                    continue

                # 1️⃣ Add 'P' (Present)
                # Resets trailing Ls
                dp[i + 1][j][0] = (dp[i + 1][j][0] + dp[i][j][k]) % MOD

                # 2️⃣ Add 'A' (Absent)
                # Only if we haven't used an 'A' yet
                if j < 1:
                    dp[i + 1][j + 1][0] = (dp[i + 1][j + 1][0] + dp[i][j][k]) % MOD

                # 3️⃣ Add 'L' (Late)
                # Only if it doesn't create 3 consecutive Ls
                if k < 2:
                    dp[i + 1][j][k + 1] = (dp[i + 1][j][k + 1] + dp[i][j][k]) % MOD

    # Sum all valid states of length n
    return sum(dp[n][j][k] for j in range(2) for k in range(3)) % MOD


# Example usage
n = 2
print("Number of valid attendance records:", checkRecord(n))
                
                