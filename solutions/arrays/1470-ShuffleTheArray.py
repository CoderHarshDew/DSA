from typing import List


class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        ans = list()

        for i in range(n):
            ans.append(nums[i])
            ans.append(nums[n + i])

        return ans

# Loop through the array once, add ith and just after that n+1 th element to ans