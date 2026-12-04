class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        ind = -1 
        n = len(nums)
        

        #Find breakpoint
        for i in range(n - 2, -1, - 1):
            if nums[i] < nums[i + 1]:
                ind = i
                break

        #Largest Permutation, Reverse to get Smallest
        if ind == -1:
            return nums.reverse()
        
        #Swap breakpoint number, with smallest number that greater than current
        for i in range(n - 1, ind, -1):
            if nums[ind] < nums[i]:
                nums[ind], nums[i] = nums[i], nums[ind]
                break
        
        #Reverse the half that after breakpoint to get minimum
        nums[ind + 1:] = reversed(nums[ind + 1:])

        #Time is O(n), Space: O(1), Slice makes it O(n) as writtend, can reverse without slice for O(1)

        return nums
