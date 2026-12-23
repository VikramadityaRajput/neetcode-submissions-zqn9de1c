class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        #i could put each item into a hashmap, mapping each number to a list contain
        nums = {}
        for n in hand:
            if n not in nums:
                nums[n] = 1
            else:
                nums[n] += 1
                #now each number maps to its frequency
        hand = sorted(hand)
        for n in hand:
            if nums[n] == 0:
                continue
            for j in range(groupSize):
                p = n+j
                if p not in nums or nums[p] == 0:
                    return False
                nums[p] -= 1
        return True