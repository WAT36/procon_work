import math

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = math.isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True

class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        ans=0
        for i in range(len(nums)):
            if is_prime(nums[i][i]):
                ans=max(ans,nums[i][i])
            if is_prime(nums[i][len(nums) - i - 1]):
                ans=max(ans,nums[i][len(nums) - i - 1])
        return ans