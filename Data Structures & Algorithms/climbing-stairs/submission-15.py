class Solution:
    def climbStairs(self, n: int) -> int:
        phi = (1 + math.sqrt(5)) / 2
        rho = (1 - math.sqrt(5)) / 2

        return int((phi**(n+1) - rho**(n+1)) / math.sqrt(5)) 