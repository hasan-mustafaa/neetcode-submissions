class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []
        used = [False] * len(nums)

        def backtrack():
            if len(sol) == len(nums):
                res.append(sol[:])
                return
            
            for i, num in enumerate(nums):
                if used[i] == True:
                    continue
                sol.append(num)
                used[i] = True
                backtrack()
                sol.pop()
                used[i] = False
        
        backtrack()
        return res
