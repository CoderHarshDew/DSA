class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_count = 0
        count = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
                continue
            max_count = max(count, max_count)
            count = 0
        max_count = max(count, max_count)
        return max_count

# Loop through array increment count if nums[i] is 1 else set max count and reset the current counter
