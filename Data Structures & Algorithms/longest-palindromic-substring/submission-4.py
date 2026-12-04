class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best_start, best_end = 0, 0

        def expand(l:int, r:int) -> tuple[int, int]:

            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            
            return l + 1, r
        

        for i in range(n):
            for left, right in ((i, i), (i, i + 1)):
                start, end = expand(left, right)
                if end - start > best_end - best_start:
                    best_start, best_end = start, end
        

        return s[best_start:best_end]
        


            