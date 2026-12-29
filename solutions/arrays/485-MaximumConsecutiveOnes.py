class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maxCount = 0
        currCount = 0

        for i in range(len(nums)):
            if nums[i] != 1:
                maxCount = max(maxCount, currCount)
                currCount = 0
                continue
            currCount += 1

        maxCount = max(currCount, maxCount)
        return maxCount

# Approach
# loop through the array and each point check if the number is not one
# when it is not one, store the greater value among currCount and maxCount in maxCount and set currCount to zero and continue to next iteration
# if the number is one, increment currCount by 1
# at the end once again store the max of currCount and maxCount in maxCount
# return maxCount