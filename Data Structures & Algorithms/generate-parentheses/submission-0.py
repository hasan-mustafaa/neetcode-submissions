class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []


        def backtrack(i, path, open_used, num_open):

            if i == 2 * n:
                res.append("".join(path[:]))
                return
            
            if open_used < n:
                path.append("(")
                backtrack(i + 1, path, open_used + 1, num_open + 1)
                path.pop()

            if num_open:
                path.append(")")
                backtrack(i + 1, path, open_used, num_open - 1)
                path.pop()
                
        backtrack(0, [], 0, 0)
        return res
    