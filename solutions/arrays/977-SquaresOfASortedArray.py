class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        f, r = 0, n - 1  # front  & rear pointers
        ans = [0 for _ in range(n)]
        fa = n - 1  # filled after pointer

        while f < r:
            if abs(nums[f]) < abs(nums[r]):
                ans[fa] = nums[r] * nums[r]
                r -= 1
            else:
                ans[fa] = nums[f] * nums[f]
                f += 1
            fa -= 1

        ans[fa] = nums[f] * nums[f]

        return ans

# Approach
# max an array of length equal to length of nums, filled with zeroes
# traverse the array using two pointer running from front and rear of the nums array
# use another pointer filled_after (fa) to keep track of the position where next squared number is to be filled
# at each point set ans[fa] to square of number whose absolute value is largets
# modify the relevant pointer (if rear decrement, if front increment, by one)
# decrement fa by one
# run this while f < r
# as this loop will stop when f == r, one position remains unfilled in ans, fill it with square of element at f (or r both works)
# return ans