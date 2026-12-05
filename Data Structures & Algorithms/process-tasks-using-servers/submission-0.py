import heapq
class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        res = []    
        busy = []
        time = 0
        free = [(weight, index) for index, weight in enumerate(servers)]
        heapq.heapify(free)

        for i, task in enumerate(tasks):
            time = max(i, time)

            if len(free) == 0:
                time = busy[0][0]
            while busy and busy[0][0] <= time:
                timefree, weight, index = heapq.heappop(busy)
                heapq.heappush(free, (weight, index))
     
            weight, index = heapq.heappop(free)
            heapq.heappush(busy, (tasks[i] + time, weight, index))
            res.append(index)


        return res
