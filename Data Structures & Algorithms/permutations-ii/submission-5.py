class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()                    # Sort so duplicates sit next to each other
        res, sol = [], []
        used = [False] * len(nums)

        def backtrack():
            # (A) Goal: every number has been placed
            if len(sol) == len(nums):
                res.append(sol[:])     # (B) Record a copy
                return

            for i, num in enumerate(nums):
                # (D) Prune 1: this exact index is already in sol
                if used[i]:
                    continue

                # (D) Prune 2: skip a duplicate at the same level of the tree
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue

                # (E) Choose
                sol.append(num)
                used[i] = True

                # (F) Explore
                backtrack()

                # (G) Unchoose
                sol.pop()
                used[i] = False

        backtrack()
        return res