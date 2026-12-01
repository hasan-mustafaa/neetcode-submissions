class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda i:i[0])
        res = 0
        prevEnd = intervals[0][1]

    
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i-1][1]:
                res += 1
                """
                it is the shortest end among the intervals that overlap each other 
                in the current cluster. Keeping the interval that ends sooner leaves 
                the most room for the next intervals to start without overlapping.
                """
                intervals[i][1] = min(intervals[i][1], intervals[i - 1][1])
        
        return res



                