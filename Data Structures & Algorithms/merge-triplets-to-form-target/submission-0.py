class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        #ignore all the invalid ones 
        #check if the valid ones contain the target
        i = 0
        f = False
        s = False
        t = False
        while i < len(triplets):
            if triplets[i][0] > target[0] or triplets[i][1] > target[1] or triplets[i][2] > target[2]:
                if i + 1 >= len(triplets):
                    break
                i += 1  #skipping the invalids
            if triplets[i][0] == target[0]:
                f = True
            if triplets[i][1] == target[1]:
                s = True
            if triplets[i][2] == target[2]:
                t = True
            i += 1
        return f and s and t
