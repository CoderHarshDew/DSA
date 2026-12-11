class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        answer = list()
        left = list()
        left.append(nums[0])
        right = list()
        right.append(nums[-1])
        n = len(nums)
        for i in range(1, n):
            left.append(left[i-1] * nums[i])
            right.append(right[i-1] * nums[n-i-1])

        for j in range(n):
            if j == 0:
                answer.append(right[n-2])
                continue
            elif j == n-1:
                answer.append(left[j-1])
                continue
            answer.append(right[n-j-2] * left[j-1])

        return answer

# Approach is to make two array of continuous products in both directions (left to right and
# opposite) then take the left product (which is product of all elements in left) and multiply
# it by right product (which is product of all elements in right) which gives the  desired value
