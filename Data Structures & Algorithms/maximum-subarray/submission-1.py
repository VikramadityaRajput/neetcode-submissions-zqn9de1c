class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #the brute force method is to check all possible subarrays for O(N^2)
        #either you extend or you start fresh
        cursum = 0
        maxsum = -10000
        for n in nums:
            cursum = max(n, cursum + n)
            maxsum = max(maxsum, cursum)
        return maxsum