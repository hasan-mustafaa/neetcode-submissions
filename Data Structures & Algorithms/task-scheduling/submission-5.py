from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq_dict = Counter(tasks)
        heap = [frequency for frequency in freq_dict.values()]
        que = deque()

        heapq.heapify_max(heap)
        time = 0

        while heap or que:
           time += 1
           if heap:
                frequency = heapq.heappop_max(heap) - 1
                if frequency:
                    que.append((frequency, time + n))
           if que and que[0][1] == time:
                heapq.heappush_max(heap, que.popleft()[0])
              
        return time

            

        