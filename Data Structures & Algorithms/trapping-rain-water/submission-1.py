class Solution:
    def trap(self, height: List[int]) -> int:
        if not height: return 0
        l, r = 0, len(height) - 1
        maxL, maxR = height[l], height[r]
        total = 0

        while l < r:
            # The smaller max limits the water level, so settle that side
            if maxL < maxR:
                l += 1
                # Update max first so a taller bar adds 0, never negative
                maxL = max(maxL, height[l])
                total += maxL - height[l]
            else:
                r -= 1
                maxR = max(maxR, height[r])
                total += maxR - height[r]

        return total

        # Time: O(n)
        # Space: O(1)