from collections import defaultdict

class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        MAX_BASKETS = 2
        left = 0
        count = defaultdict(int)   # fruit type -> how many in the window
        best_width = 0

        for right in range(len(fruits)):

            # Add the new fruit to the window
            count[fruits[right]] += 1

            # Too many types: shrink from the left until only 2 remain
            while len(count) > MAX_BASKETS:
                count[fruits[left]] -= 1
                # Remove the type once none are left, so len(count) drops
                if not count[fruits[left]]:
                    count.pop(fruits[left])
                left += 1

            # Window is valid, so update the best length
            best_width = max(best_width, right - left + 1)

        return best_width

# Time: O(n), right moves n times and left moves at most n times in total
# Space: O(1), count holds at most 3 types