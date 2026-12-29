class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums = sorted(nums)
        n = len(nums)
        closest, closest_diff = None, None

        for i in range(n):
            l, r = i + 1, n - 1

            while l < r:
                curr = nums[l] + nums[r] + nums[i]

                if curr == target:
                    return target
                else:
                    if curr < target:
                        l += 1
                    else:
                        r -= 1

                    curr_diff = abs(target - curr)

                if closest_diff is None or closest_diff > curr_diff:
                    closest = curr
                    closest_diff = curr_diff

        return closest

# Approach
# sort the array so that we can expect what comes next when we move the pointers
# loop through the array
# each time use two additional pointer, one points to i+1 (l) and the other to rear (n-1) (r)
# use a nested loop which runs while l < r
# each time calculate the sum of the numbers at the three pointers
# if the sum is equal to the target, return the target (or the sum, both work)
# else calculate the absolute difference of the sum and the target
# store these in closest and closest_diff if they are none
# else check if the curr_diff is less than closest_diff, if it is, it means we found a sum which is closer to target, so update closest and closest_diff
# return closest