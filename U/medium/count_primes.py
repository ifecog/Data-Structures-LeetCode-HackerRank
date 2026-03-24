"""Given an integer n, return the number of prime numbers that are strictly less than n."""

def countPrimes(n):
    # No primes less than 2
    if n <= 2:
        return 0
    
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    
    # Only need to check up to sqrt(n)
    p = 2
    while p * p < n:
        if is_prime[p]:
            # Mark all multiples of p as non prime
            # Start from p * p since smaller multiples have already been matched
            for multiple in range(p * p, n, p):
                is_prime[multiple] = False
        
        p += 1
    
    return sum(is_prime)

print(countPrimes(10))