class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        """
        Avoiding Duplicate methods:
        1. Use set for res
        2. Sort, then skip duplicates
        """

        res, sol = [], []
        nums.sort()

        def backtracking(i:int):
            
            if i == len(nums):
                return res.append(sol[:])
            
                   
            sol.append(nums[i])
            backtracking(i + 1)
            sol.pop()

            while i + 1 <= len(nums) - 1 and nums[i] == nums[i + 1]:
                i += 1

            backtracking(i + 1)
            
        
        backtracking(0)
        return res