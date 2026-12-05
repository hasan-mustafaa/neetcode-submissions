class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Farthest index we can reach using the indices we've passed so far
        maxIdx = 0

        for i in range(len(nums)):
            # If this index is past our best reach, no earlier jump can land here
            if i > maxIdx:
                return False

            # From index i, the farthest we could go is i + nums[i]
            # Keep the best reach seen so far
            maxIdx = max(maxIdx, i + nums[i])

            # If our reach covers the last index, we can finish
            if maxIdx >= len(nums) - 1:
                return True

# Time: O(n), one pass through the array
# Space: O(1), only one extra variable (maxIdx)