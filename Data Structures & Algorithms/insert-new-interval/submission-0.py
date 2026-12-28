class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        res = []
        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:] #if the end value is before the start value just add and return
            elif newInterval[0] > intervals[i][1]: #if the start is greater than end
                res.append(intervals[i])
            else:
                newInterval = [min(intervals[i][0],newInterval[0]), max(intervals[i][1], newInterval[1])] #merging the intervals and try again
        res.append(newInterval)
        return res 
        
