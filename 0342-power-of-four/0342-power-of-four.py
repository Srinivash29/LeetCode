class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        a = n
        while a > 1:
            if a % 4 != 0:
                return False
            a //= 4
        return a == 1