class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_streak = 0


        for num in num_set:
            if num - 1 not in num_set:
                #If num - 1 not in num_set, that means that it's the beginning of the streak, hence initialised to one
                curr_streak = 1 
                while num + curr_streak in num_set:
                    curr_streak += 1
                max_streak = max(curr_streak, max_streak)

        return max_streak


