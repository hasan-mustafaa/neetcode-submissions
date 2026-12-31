class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        num_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        if not digits:
            return res


        def backtrack(i, path):

            if i == len(digits):
                res.append("".join(path[:]))
                return
            
            for j in range(len(num_map[digits[i]])):
                path.append(num_map[digits[i]][j])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return res
        
