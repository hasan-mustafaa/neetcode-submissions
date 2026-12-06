class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, sol = [], []              # res: all answers, sol: current partial permutation (shared state)
        used = [False] * len(nums)     # used[i] is True if nums[i] is already in sol (shared state)

        def backtrack():
            # (A) Goal: every number has been placed
            if len(sol) == len(nums):
                res.append(sol[:])     # (B) Record a copy, since sol keeps changing
                return

            # (C) Choices: any number, since order matters in permutations
            for i, num in enumerate(nums):
                # (D) Prune: skip numbers already in the current permutation
                if used[i] == True:
                    continue

                # (E) Choose: add num and mark it as used
                sol.append(num)
                used[i] = True

                # (F) Explore: fill the next position
                backtrack()

                # (G) Unchoose: undo both changes so the next choice starts clean
                sol.pop()
                used[i] = False

        backtrack()                    # Start with an empty permutation
        return res