class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        ans = []
        
        for q in queries:
            i = 0
            mini = float("inf")
            while i < len(intervals) and intervals[i][0] <= q:
                if intervals[i][1] >= q:
                    mini = min(mini, intervals[i][1] - intervals[i][0] + 1)
                i += 1
            mini = -1 if mini == float("inf") else mini
            
            ans.append(mini)

        return ans