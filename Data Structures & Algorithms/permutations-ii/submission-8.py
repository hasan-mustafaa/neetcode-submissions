class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = [False] * len(nums)     # Which indices are already in path (shared)

        def backtrack(path):
            if len(path) == len(nums):
                res.append(path[:])
                return

            seen = set()               # Values already tried in THIS slot (fresh per call)

            for i, num in enumerate(nums):
                # This index is already in path
                if used[i]:
                    continue

                # This value was already tried in this slot
                if num in seen:
                    continue
                seen.add(num)

                path.append(num)
                used[i] = True
                backtrack(path)
                path.pop()
                used[i] = False

        backtrack([])
        return res