class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        breakpoints = set()

        for num in nums:
            if num - 1 not in s:
                breakpoints.add(num - 1)

        ans = 0

        for num in breakpoints:
            curr = 0
            while True:
                if num + 1 not in s:
                    break
                num += 1
                curr += 1
            ans = max(ans, curr)

        return ans

# Approach, use a set or hashmap for O(1) lookup and identify numbers for which num-1
# does not exist in nums, these numbers are start of a sequence
# Then iteratively check if the next number exists, if yes increment sequence length else
# set ans to whatever is greater
