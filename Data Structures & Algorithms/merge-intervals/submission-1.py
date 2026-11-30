class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda interval: interval[0])
        res = [(intervals[0])]

        for interval in intervals:
            if interval[0] <= res[-1][1]:
                #Prev End may be bigger or smaller than current end
                if interval[1] <= res[-1][1]:
                    continue
                
                p_start, p_end = res.pop()
                res.append([p_start, interval[1]])
                continue
            
            res.append(interval)
        
        return res




