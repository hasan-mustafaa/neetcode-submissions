from collections import defaultdict
class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        MAX_BASKETS = 2
        left = 0
        count = defaultdict(int)
        best_width = 0
        

        for right in range(len(fruits)):

            count[fruits[right]] += 1

            while len(count) > MAX_BASKETS:
                count[fruits[left]] -= 1
                if not count[fruits[left]]:
                    count.pop(fruits[left])
                left += 1


            best_width = max(best_width, right - left + 1)
        

        return best_width
