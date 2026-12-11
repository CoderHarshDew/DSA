class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        leadingZero = -1
        seenZero = False
        nextZero = -1

        for idx, num in enumerate(nums):
            if not seenZero and num == 0:
                leadingZero = idx
                print('set leadingZero = ', leadingZero)
                seenZero = True
            elif seenZero and num == 0:
                if nextZero == -1:
                    nextZero = idx
                else:
                    nextZero = min(nextZero, idx)

                print('set nextZero = ', nextZero)

            if seenZero and num != 0:
                nums[leadingZero], nums[idx] = nums[idx], nums[leadingZero]
                print('swapped', nums[leadingZero], nums[idx])
                if nextZero == -1:
                    leadingZero = idx
                    print('set leadingZero = ', leadingZero)
                    print('because nextZero not set')
                else:
                    if idx < nextZero:
                        leadingZero = idx
                        print('set leadingZero = ', leadingZero)
                        print('because idx < nextZero')
                    else:
                        print(idx, nextZero)
                        leadingZero = nextZero
                        print('set leadingZero = ', leadingZero)
                        nextZero = -1
                        print('set nextZero = ', nextZero)

            print(nums)


s = Solution()
# s.moveZeroes([4,2,4,0,0,3,0,5,1,0])
s.moveZeroes([0, 0, 3, 0, 1, 1])