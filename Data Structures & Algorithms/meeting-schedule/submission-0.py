"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda i: (i.start, i.end))

        curr = 0

        while curr + 1 < len(intervals):
            if intervals[curr].end > intervals[curr + 1].start:
                # overlap
                return False
            curr += 1
        
        return True
