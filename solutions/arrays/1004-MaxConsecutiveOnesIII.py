class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxWinSize, currWinSize = 0, 0
        n = len(nums)
        zeroCount = 0
        zeroes = list()
        z = 0

        for i in range(n):
            if nums[i] == 0:
                zeroes.append(i)

                if zeroCount + 1 > k:
                    maxWinSize = max(currWinSize, maxWinSize)
                    z += 1
                    currWinSize = i - zeroes[z - 1]
                    continue

                zeroCount += 1
            currWinSize += 1

        return max(currWinSize, maxWinSize)

# Approach:
# loop through the array counting number of zeroes in the current window
# if the count exceeds k, the window becomes invalid, store the max windows size
# set the current windows size to current index - first index of zero in current window, skip to next iteration
# when zero count does not exceed k, increment currWinSize and zero count (if current number is zero)