class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()

        def backtrack(i, path, p_sum):
            
            if i == len(candidates) or p_sum > target:
                if p_sum == target:
                    res.append(path[:])
                return
            
            path.append(candidates[i])
            backtrack(i + 1, path, p_sum + candidates[i])
            path.pop()

            while i < len(candidates) - 1 and candidates[i] == candidates[i + 1]:
                i += 1
            
            backtrack(i + 1, path, p_sum)
        
        backtrack(0, [], 0)

        return res