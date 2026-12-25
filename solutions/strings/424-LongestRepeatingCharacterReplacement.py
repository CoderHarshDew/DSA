class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = dict.fromkeys(s, 0)

        ans = 0
        mFreq = 0
        j = 0

        for i, ch in enumerate(s):

            freq[ch] += 1
            mFreq = max(mFreq, freq[ch])

            if i - j + 1 - mFreq > k:
                freq[s[j]] -= 1
                j += 1

            ans = max(ans, i - j + 1)

        return ans

# Approach
# Use a sliding window and hash table
# two pointers j and i point to start and end of the string, i keeps moving via for the loop
# at each step check if a given window is valid, its valid if window size - mFreq <= k
# window size is given by i - j + 1
# if its invalid, decrement frequency of element at index j and move j up by one1
# at each step take the maximum of ans and window size (after confirming its valid)
# return ans