class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #i guess just start at the end and work backwards
        j = 1
        goal = len(nums) - 1
        if len(nums) == 1:
            return True
        for i in range(len(nums) - 2, -1, -1):
            if nums[i] >= j:
                goal = i
                j = 1
            else:        
                j += 1
        return goal == 0
