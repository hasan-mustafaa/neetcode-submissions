class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combination = []

        nums.sort()

        def backtrack(i:int, remaining:int) -> None:

            if remaining == 0:
                res.append(combination.copy())
                return
            

            if i >= len(nums) or nums[i] > remaining:
                return
            
            #Pick
            combination.append(nums[i])
            backtrack(i, remaining - nums[i])

            #No Pick
            combination.pop()
            backtrack(i + 1, remaining)

        
        backtrack(0, target)
        return res
