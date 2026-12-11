class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        d = dict.fromkeys(nums, 0)
        for num in nums:
            d[num] += 1

        missing = 0
        duplicate = 0
        for i in range(1, len(nums) + 1):
            if i not in d:
                missing = i
        for k in d:
            if d[k] == 2:
                duplicate = k
        return duplicate, missing

# Use a dict to count frequencies of elements in nums
# loop till len(nums) + 1 and identify the missing element, takes O(1) time using dict lookup
# check the hash table / dict to see which element  has f = 2, that's the  duplicate