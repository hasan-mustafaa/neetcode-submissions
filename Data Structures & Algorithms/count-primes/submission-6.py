import math

class Solution:
    def countPrimes(self, n: int) -> int:
        if n < 2:
            return 0

        # Assume all are prime, then cross out composites
        isPrime = [True for i in range(n)]
        isPrime[0] = isPrime[1] = False

        # Only need i up to sqrt(n)
        for i in range(2, math.ceil(math.sqrt(n))):
            if isPrime[i]:
                # Start at i * i, smaller multiples were already crossed out
                for j in range(i * i, n, i):
                    isPrime[j] = False

        # True counts as 1
        return sum(isPrime)

# Time: O(n log log n), each prime p crosses out about n / p numbers
# Space: O(n), the isPrime list