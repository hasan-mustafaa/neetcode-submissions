class Solution:
    def minWindow(self, s: str, t: str) -> str:
        left = 0
        need = Counter(t)
        curr_win = Counter()
        required, formed = len(need), 0
        min_left, min_len = 0, float("inf")

        for right in range(len(s)):
            char = s[right]
            curr_win[char] += 1

            if char in need and curr_win[char] == need[char]:
                formed += 1

            while formed == required:
                win_width = right - left + 1
                if win_width < min_len:
                    min_len = win_width
                    min_left = left

                char = s[left]
                curr_win[char] -= 1
                left += 1

                if char in need and curr_win[char] < need[char]:
                    formed -= 1
        
        return s[min_left:min_left + min_len] if min_len != float("inf") else ""

