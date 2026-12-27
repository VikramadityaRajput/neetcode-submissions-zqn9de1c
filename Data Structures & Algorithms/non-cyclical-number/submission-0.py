class Solution:
    def isHappy(self, n: int) -> bool:
        #loop of squaring x % 10, x // 10
        x = n
        total = 0
        valid = set()
        while (True):
            while (x != 0):
                temp = x % 10 # nth digit
                total += temp ** 2 #squrae it
                x //= 10 #floor division by 10 
            x = total #reset x's value to the sum of the squares
            total = 0
            if x == 1:
                return True
            elif x in valid: #sets have O(1) lookup
                return False #if weve already seen it before return false
            valid.add(x) #addding to the set

