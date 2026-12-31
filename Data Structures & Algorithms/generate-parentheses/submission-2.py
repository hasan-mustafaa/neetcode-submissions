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
    

    """
    Key Ideas:
    1. You can have upto n, open brackets
    2. Keep track of how many open brackets have not been closed, 
        while there is an open bracket with no closing bracket, add a closing
    3. Base Case is when we reach the maximum length which is 2n
    """