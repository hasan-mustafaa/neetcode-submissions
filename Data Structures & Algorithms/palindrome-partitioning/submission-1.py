class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        def isPalindrome(slice):
            l, r = 0, len(slice) - 1

            while l < r:
                if slice[l] != slice[r]:
                    return False
                l += 1
                r -=1
            return True
        
        def backtrack(i, path):

            if i == len(s):
                res.append(path[:])
                return
            
            for j in range(i, len(s)):
                if isPalindrome(s[i:j + 1]):
                    path.append(s[i:j + 1]) #May need to modify existing position instead of adding a new one
                    backtrack(j  + 1, path)
                    path.pop()

        backtrack(0, [])
        return res
