class Solution:
    def maxArea(self, height: list[int]) -> int:
        mArea = 0
        n = len(height)
        p = n - 1
        i = 0

        while i < p:
            mArea = max(mArea, min(height[p], height[i]) * abs(p-i))

            if  height[p] < height[i]:
                p -= 1
            else:
                i += 1


        return mArea

# approach using two pointers traverse the array from  both direction, moving the pointer
# with smaller height inwards towards the center.
# at each step calculate the area and store the max as mArea
# return mArea at the end