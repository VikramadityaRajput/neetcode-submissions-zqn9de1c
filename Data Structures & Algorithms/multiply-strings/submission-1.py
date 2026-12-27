class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        #int(num1) and int(num2)
        #multiply them
        #add to front each digit
        product = int(num1) * int(num2)
        if product == 0:
            return "0"
        res = ""
        while product != 0:
            a = str(product % 10) #capture the digit
            product //= 10 #floor divide it
            res += a #add it to the result
        return res[::-1] #return the reverse of the string