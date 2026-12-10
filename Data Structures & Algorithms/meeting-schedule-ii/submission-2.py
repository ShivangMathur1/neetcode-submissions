"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x: [x.start, x.end])
        prevEnds = [intervals[0].start]

        for i in intervals:
            found = False
            for j in range(len(prevEnds)):
                if prevEnds[j] <= i.start:
                    prevEnds[j] = i.end
                    found = True
                    break
            if not found:
                prevEnds.append(i.end)
            print((i.start, i.end), *prevEnds)

        return len(prevEnds)