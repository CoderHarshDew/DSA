class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        j = 0
        k = 0

        for i in range(len(nums)):
            if i == j:
                if nums[i] != val:
                    j += 1
                    k += 1
                continue

            if nums[i] != val:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
                k += 1

        return k

# Approach, use two pointers, first stores location of first element == val
# the second traverses the array
# when second finds an element != val, swap them
# when both pointer point at same number and it is not val, increment first pointer
# at each swap (or when both pointer same and != val) increment counter k