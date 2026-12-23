class Solution:
    def reverse(self, x: int) -> int:
        isNeg = False
        if x < 0:
            isNeg = True
            x *= -1
        res = ""
        for i in range(15):
            res += str(x % 10)
            x = int(x/10)
            if x == 0:
                break
        num = int(res)
        if num > 2**31:
            return 0
        if isNeg:
            num *= -1
        return num
            