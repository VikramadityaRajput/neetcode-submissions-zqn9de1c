class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        
        def dfs(i, a):
            if a == amount: #if you get to the target amount youre looking for
                return 1
            if a > amount: #if you can't get to the target then its just 0
                return 0
            if i == len(coins): #if theres no more coins left to look at
                return 0
            if (i, a) in cache: #if its already in cache just save urself the work
                return cache[(i, a)]
            
            cache[(i, a)] = dfs(i, a + coins[i]) + dfs(i + 1, a) #2 decisions, take or skip the coin
            return cache[(i, a)]
        
        return dfs(0,0)
        