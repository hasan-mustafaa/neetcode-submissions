class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []

        def backtrack(i:int):
            
            if i == len(nums):
                return res.append(sol[:])

            #No Pick
            backtrack(i + 1)

            #Pick
            sol.append(nums[i])
            backtrack(i + 1)
            sol.pop()

        

        backtrack(0)
        return res