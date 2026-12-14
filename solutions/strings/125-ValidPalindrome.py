class Solution:
    def isPalindrome(self, s: str) -> bool:

        t = "".join(c for c in s if c.isalnum())

        n = len(t)

        for i in range(round(n / 2)):
            if t[i].lower() != t[n - i - 1].lower():
                return False

        return True

# Approach first remove all non-alnum character
# use two pointers to traverse the array from both direction (front and back)
# compare each character in lowercase, if mismatch found not palindrome
# you perform operations on the  magnitude of n when removing non-alnum characters
# and traverse with pointer comparison until half point of the array
# so time complexity is O(n), space complexity is O(n) if you store the non-alnum string separately