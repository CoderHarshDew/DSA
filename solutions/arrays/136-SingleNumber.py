class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        counts = dict.fromkeys(nums, 0)

        for num in nums:
            counts[num] += 1

        for k in counts:
            if counts[k] == 1:
                return k

# The approach is to use a dict to count the frequencies of elements in nums
# Then check which one has frequency of 1 exactly and return it.