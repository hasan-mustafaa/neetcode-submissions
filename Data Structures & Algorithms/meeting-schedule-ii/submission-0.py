"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])

        max_count, count = 0, 0
        s_pointer, e_pointer = 0, 0

        """
        We know s_pointer will reach end, before end times, because, 
        they are smaller than their respective halves
        """
        while s_pointer < len(intervals):
            if start[s_pointer] < end[e_pointer]:
                count += 1
                s_pointer += 1
                max_count = max(max_count, count)
            else: 
                count -= 1
                e_pointer += 1
        
        return max_count

            
        
