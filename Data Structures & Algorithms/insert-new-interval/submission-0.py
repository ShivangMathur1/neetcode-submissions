class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        newStart, newStop = newInterval
        res = []
        
        for i, (start, stop) in enumerate(intervals):
            if newStart > stop:
                res.append([start, stop])
            elif newStop < start:
                return [*res, [newStart, newStop], *intervals[i:]]
            else:
                newStart = min(start, newStart)
                newStop = max(stop, newStop)
            
        return res + [[newStart, newStop]]