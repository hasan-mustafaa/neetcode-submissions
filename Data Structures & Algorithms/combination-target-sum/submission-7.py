class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(i, path, p_sum):

            if p_sum == target:
                    res.append(path[:])
                    return
            if i == len(nums) or p_sum > target:
                return 

            path.append(nums[i])
            backtrack(i, path, p_sum + nums[i])
            path.pop()

            backtrack(i + 1, path, p_sum)
        
        backtrack(0, [], 0)
        return res


            



