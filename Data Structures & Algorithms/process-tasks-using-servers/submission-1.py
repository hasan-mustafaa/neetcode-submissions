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

        """
        1. Check max, between i and time because task can't start before it arrives (i), and the clock can't go backwards after waiting.
        2. If free is empty then, we need to jump time ahead so we can free up busy servers
        3. Free up busy servers
        4. Process tasks
        5. Return res
        """
