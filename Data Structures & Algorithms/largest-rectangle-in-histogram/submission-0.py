class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # (R - L) * Min Height
        stk = []
        max_area = 0
        stk_len = len(heights)


        for i, height in enumerate(heights):

            start = i
            #Condition that breaks rectangle
            while stk and height < stk[-1][-1]:
                stk_i, stk_h = stk.pop()
                curr_area = (i - stk_i) * stk_h
                max_area = max(max_area, curr_area)
                start = stk_i


            stk.append((start, height))
        

        #Process values left on the stack
        while stk:
            stk_i, stk_h = stk.pop()
            curr_area = (stk_len - stk_i) * stk_h
            max_area = max(max_area, curr_area)

        return max_area

    