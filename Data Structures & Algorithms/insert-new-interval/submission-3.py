class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        i = 0

        while i < len(intervals) and intervals[i][1] < newInterval[0]:
            i += 1

        j = i
        start, end = newInterval
        while j < len(intervals) and intervals[j][0] <= newInterval[1]:
            start = min(intervals[j][0] , start)
            end = max(intervals[j][1] , end)
            j += 1
        
        intervals[i:j] = [[start,end]]
        return intervals


        


        
            
            
                
            
            
            