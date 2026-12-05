class Solution:
    def jump(self, nums: List[int]) -> int:
        l, r = 0, 0
        jumps = 0

        while r < len(nums) - 1:
            maxInd = 0

            for i in range(l, r + 1):
                maxInd = max(maxInd, i + nums[i])
            

            l = r + 1
            r = maxInd
            jumps += 1
        

        return jumps
           
        