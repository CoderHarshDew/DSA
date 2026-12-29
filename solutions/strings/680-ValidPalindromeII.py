class Solution:
    def validPalindrome(self, s: str) -> bool:
        char_deleted = False
        n = len(s)
        l, r = 0, n - 1

        while l < r:
            if s[l] != s[r]:
                return self.isPalindrome(s, l + 1, r) or self.isPalindrome(s, l, r - 1)
            l += 1
            r -= 1

        return True

    def isPalindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

# Approach:
# Use two pointers to traverse the array, one from the front (index = 0) and one from the rear (index = len(s) - 1)
# at each step check if characters at both pointers match
# If they don't check if string is palindrome by skipping left and right ones, if any returns true, return true, else false
# if no character mismatch is ever found, return true