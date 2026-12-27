class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1
        if n == 1:
            return x
        if x == 1:
            return 1
        if x == 0:
            return 0
        if x == -1:
            return 1 if n % 2 == 0 else -1
        res = 1
        if n < -1000000:
            return 0
        if n < 0: # if its negative 
            for i in range(-1 * n):
                res /= x
        else:
            for i in range(n):
                res *= x
        return res