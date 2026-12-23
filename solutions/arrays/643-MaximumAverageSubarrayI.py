class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        mAverage = 0
        n = len(nums)
        total = 0

        for j in range(k):
            total += nums[j]

        mAverage = total / k

        for i in range(k, n):
            total -= nums[i - k]
            total += nums[i]
            mAverage = max(mAverage, total / k)

        return mAverage

# Approach, first calculate the total of first k elements and store its average
# then, loop through the array, subtract the first element in the subarray from total and adding the next element to it
# at each step, divide total by k, and store the maximum