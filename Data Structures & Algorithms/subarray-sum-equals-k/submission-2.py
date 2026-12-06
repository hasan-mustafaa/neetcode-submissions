class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum, count = 0, 0
        prefix_map = defaultdict(int)

        for num in nums:

            if prefix_sum in prefix_map:
                prefix_map[prefix_sum] += 1
            else:
                prefix_map[prefix_sum] = 1

            prefix_sum += num

            if (prefix_sum - k) in prefix_map: 
                count += prefix_map[prefix_sum - k]

        
        return count