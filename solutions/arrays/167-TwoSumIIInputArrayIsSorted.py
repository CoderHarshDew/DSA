class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        n = len(numbers)
        p = n - 1

        for curr in range(n):
            diff = target - numbers[curr]

            while numbers[p] >= diff:
                if numbers[p] == diff:
                    return curr + 1, p + 1
                p -= 1

# Approach use two pointers to traverse the array from both ends
# from the front, calculate  the difference of current number  and target
# decrease the rear traverse pointer by one until the current number from back becomes less than
# the difference of current front number and target
# when a number matching the difference is found return their 1 based index
