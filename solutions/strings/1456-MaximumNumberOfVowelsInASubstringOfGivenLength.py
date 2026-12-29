class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        vowelCount = 0
        maxVowelCount = 0
        vowels = {'a', 'e', 'i', 'o', 'u'}

        for i in range(n):
            if not i < k:
                if s[i - k] in vowels:
                    vowelCount -= 1

            if s[i] in vowels:
                vowelCount += 1

            maxVowelCount = max(vowelCount, maxVowelCount)

        return max(vowelCount, maxVowelCount)

# Approach
# using a sliding window traverse the string
# until the substring's length reaches k just check if the current character is a vowel, if it is increment the vowelCount
# once substring length becomes k, at each iteration check if character at i-k is a vowel, if yes decrement vowelCount
# at each step store the maxVowelCount
# return maxVowelCount