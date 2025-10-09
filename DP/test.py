def fibonacci(num):
    if num <= 1:
        return num
    
    return fibonacci(num - 1) + fibonacci(num - 2)


def fib(num, memo={}):
    if num in memo:
        return memo[num]

    if num <= 1:
        return num
    
    memo[num] = fib(num - 1, memo) + fib(num - 2, memo)
    
    return memo[num]


def fibo(n):
    if n <= 1:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def fibon(n):
    if n <= 1:
        return n
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

    
print(fibon(10))

