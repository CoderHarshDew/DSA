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

        # if total >= target:
        #     currLen += 1

        # while total >= target:
        #     total -= nums[last_index]
        #     last_index += 1
        #     currLen -= 1

        return min(minLen, currLen)

s = Solution()
print(s.minSubArrayLen(11, [1,2,3,4,5]))