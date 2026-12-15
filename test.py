class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        swapCount = 0
        distinctBefore = 0
        n = len(nums)

        for i in range(n):
            if i < n - 1 and nums[i] != nums[i + 1]:
                nums[i+1], nums[distinctBefore] = nums[distinctBefore], nums[i+1]
                swapCount += 1

            distinctBefore += 1


        return distinctBefore - swapCount

s = Solution()
print(s.removeDuplicates([1,1,2]))