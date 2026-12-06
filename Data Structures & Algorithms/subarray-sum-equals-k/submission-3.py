class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # prefix_sum: sum of everything seen so far
        # count: number of subarrays found that add up to k
        prefix_sum, count = 0, 0

        # prefix_map[p] = how many times a start point with sum p has appeared
        prefix_map = defaultdict(int)

        for num in nums:

            # Store the sum from BEFORE this number (a valid start point)
            # This must happen before the lookup so [num] alone can be found
            if prefix_sum in prefix_map:
                prefix_map[prefix_sum] += 1
            else:
                prefix_map[prefix_sum] = 1

            # Add this number: prefix_sum is now the sum through the current index (the end point)
            prefix_sum += num

            # A subarray from a start point to here sums to k when
            # (end sum) - (start sum) == k, so the start sum we need is prefix_sum - k
            if (prefix_sum - k) in prefix_map:
                # Each earlier start with that sum gives one valid subarray
                count += prefix_map[prefix_sum - k]

        return count