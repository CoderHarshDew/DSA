class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d = dict()

        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = list()
            d[nums[i]].append(i)

        for key in d:
            if len(d[key]) > 1:
                for i in range(len(d[key])):
                    for j in range(len(d[key])):
                        if i == j:
                            continue
                        elif abs(d[key][i] - d[key][j]) <= k:
                            return True

        return False

# Approach use a dict and store indices of duplicate elements in a list corresponding to
# that number, then take their abs diff and compare with k, still worst case O(n^2)
# when there are two unique elements in the  list with each having count = n/2

    def containsNearbyDuplicate2(self, nums: list[int], k: int) -> bool:
        d = dict()

        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = list()
            d[nums[i]].append(i)

        for key in d:
            if len(d[key]) > 1:
                for i in range(len(d[key])):
                    if i == len(d[key]):
                         continue
                    elif abs(d[key][i] - d[key][i + 1]) <= k:
                        return True
        return False

# Approach use a dict and store indices of duplicate elements in a list corresponding to
# that number, then using a sliding  window we check if for two duplicate elements,
# the difference of their indices is <= k.
# Sliding window works as the d always contains pre-sorted list so the diff  of i and i+1 th
# index's elements for d[key] which is the index of duplicate number is always minimum

    def containsNearbyDuplicate3(self, nums: list[int], k: int) -> bool:
        d = dict.fromkeys(nums, -1)

        for i, num in enumerate(nums):
            if d[num] == -1:
                d[num] = i
                continue
            if abs(d[num] - i) <= k:
                return True
            d[num] = i

        return False

# Approach, use a dict to store the last index where a number was seen, at start set each to -1
# Then when you see the same number again, compare there diff with k, if less return True
# Takes O(n) time as we loop only once.