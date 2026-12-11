class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        frequency = dict.fromkeys(nums, 0)

        for num in nums:
            frequency[num] += 1

        n = len(nums)
        for k in frequency.keys():
            if frequency[k] > (n / 2):
                return k

# Approach is to use a dict or hashmap to count the frequencies of unique elements
# The counting is done using an explicit loop instead of .count method
# in order to avoid O(m x n) time  complexity,
# where n = len of nums and m = number of unique elements
# Then compare the frequencies till you find an element for which frequency is greater
# than n / 2
