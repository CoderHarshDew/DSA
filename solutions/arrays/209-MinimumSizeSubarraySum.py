class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        i, n = 0, len(nums)
        minLen = n
        currLen = 0
        total = 0
        last_index = 0
        f = False

        if sum(nums) < target:
            return 0

        while i < n or total >= target:
            if total < target:
                total += nums[i]
                i += 1
                currLen += 1
            else:
                if i < n:
                    minLen = min(minLen, currLen)
                else:
                    f = True
                total -= nums[last_index]
                last_index += 1
                currLen -= 1

        if f:
            currLen += 1

        return min(minLen, currLen)

# Approach
# loop through array while i < n or total >= target, at each step
# add next element if subarray sum is less than target, increment currLen and i
# remove array at last_index (the starting point of subarray) if subarray sum is >= target
# at the remove step, if i < n store the minimum of currLen and minLen in minLen (this is initialized as len of nums so any currLen is always smaller)
# at remove step if not i < n set flag to True, this flag allows correction of currLen, which is 1 less that number of elements required (as we subtract when total >= target)
# at remove step remove element at last_index, increment last_index and decrement currLen
# after the loop if flag is True, increment currLen
# return min of currLen and minLen
# the loop runs during total >= target so that extra elements at subarray start can be removed,
# for example if target is 11, subarray is [2, 3, 4, 5] and array ends, this removes the 2 in the beginning, but as it check total >= target, it also removes 3, so currLen is incremented via flag

