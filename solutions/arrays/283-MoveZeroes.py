class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = 0

        for i in range(len(nums)):
            if i == k:
                if nums[i] != 0:
                    k += 1
                continue
            if nums[i] != 0:
                nums[k], nums[i] = nums[i], nums[k]
                k += 1

# Approach use two pointers, the first one stores location of first zero (which needs to be swapped)
# The second one traverses the array
# When the second one finds a non-zero element, swap elements at both pointers
# However, if both pointers point to same number, skip, if the number is non-zero, increase both pointers, one manually one by loop