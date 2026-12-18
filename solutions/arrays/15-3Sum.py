class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        solution = list()
        n = len(nums)
        nums = sorted(nums)

        for i in range(n - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j, k = i + 1, n - 1

            while j < k:
                currSum = nums[i] + nums[j] + nums[k]

                if currSum < 0:
                    j += 1
                elif currSum > 0:
                    k -= 1
                else:
                    solution.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return solution

# Approach, sort the array so we know where which kind of (greater and smaller) numbers will be
# fix a number at index i (after skipping its duplicates)
# traverse the  array using two pointers one from array rear and other from i+1 th  index
# calculate total, if its less than -nums[i] move pointer j (the  one initialized as i+1) up
# if total is greater than -nums[i] move pointer k (rear pointer) inwards.
# doing so means adding a greater number if total is smaller and adding a smaller number if its
# greater
# when an exact match is found add it to solution and then skip all duplicates of nums[j] and
# nums[k]