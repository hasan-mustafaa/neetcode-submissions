class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []
        used = [False] * len(nums)     # Which indices are already in sol (shared)

        def backtrack():
            # (A) Goal: every number has been placed
            if len(sol) == len(nums):
                res.append(sol[:])     # (B) Record a copy
                return

            seen = set()               # Values already tried in THIS slot (fresh per call)

            for i, num in enumerate(nums):
                # (D) Prune 1: this index is already in sol
                if used[i]:
                    continue

                # (D) Prune 2: this value was already tried in this slot
                if num in seen:
                    continue
                seen.add(num)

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