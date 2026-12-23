class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(cost) > sum(gas):
            return -1
        total = 0 # now we know the total amount of gas avaialbe > cost
        res = 0
        for i in range(len(gas)):
            total = total + gas[i] - cost[i]
            if total < 0:
                res = i + 1
                total = 0  
        return res

        