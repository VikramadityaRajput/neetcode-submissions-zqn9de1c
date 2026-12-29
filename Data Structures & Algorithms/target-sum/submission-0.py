class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #at every index we can either add or subtract
        #once were at the end we check if we hit the target and add 1 to the result
        #this is O(2^n) if we just brute force dfs(i) at every index
        total = sum(nums)
        dp = [defaultdict(int) for _ in range(len(nums) + 1)] #default dict fixes my isssue on if the sum is 0
        dp[0][0] = 1 #base case
        #the given index i,j represents the amount of ways to sum to j using the first i elements
        for i in range(len(nums)):
            for cur_sum, count in dp[i].items(): #for every sum,count pair in a given row do this
                dp[i+1][cur_sum + nums[i]] += count #however many ways you got there just add count
                dp[i+1][cur_sum - nums[i]] += count
        
        return dp[len(nums)][target]