class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        distinctBefore = 1
        lastCorrectNum = -101
        n = len(nums)

        for i in range(1, n):
            if nums[i] != nums[i - 1] and nums[i] > lastCorrectNum:
                lastCorrectNum = nums[i]
                nums[i], nums[distinctBefore] = nums[distinctBefore], nums[i]
                distinctBefore += 1

        return distinctBefore

# approach, use two pointers, one points at index before which only distinct numbers stay
# the other traverses the array
# use a third variable to store the last correct number
# now every time you see a new unique (behind whom is a different element) which is larger than last correct number
# move it to index before which every distinct number exists, increment distinctBefore pointer
# and set lastCorrectNum to this new unique number
# we use lastCorrectNum so that we don't accidentally consider a duplicate number as unique
# The loop runs only once so its O(n) time and solution uses fixed number of variables so O(1) space