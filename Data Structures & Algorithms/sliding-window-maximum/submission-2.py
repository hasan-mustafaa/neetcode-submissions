from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        left = 0
        max_que = deque()
        res = []

        for right in range(len(nums)):

            while max_que and max_que[-1] < nums[right]:
                max_que.pop()
            max_que.append(nums[right])

            while right - left + 1 > k:
                if nums[left] == max_que[0]:
                    max_que.popleft()
                left += 1

            if right - left + 1 == k:
                res.append(max_que[0])

        return res



        
