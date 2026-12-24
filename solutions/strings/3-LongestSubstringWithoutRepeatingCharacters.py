class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = dict()
        seen_rev = dict()
        longestSubstringLen = 0
        currSubstringLen = 0
        prev_i = 0

        for i, ch in enumerate(s):
            if ch in seen:
                longestSubstringLen = max(longestSubstringLen, currSubstringLen)
                currSubstringLen = i - seen[ch] - 1
                temp = seen[ch] + 1

                for j in range(prev_i, seen[ch] + 1):
                    if j in seen_rev:
                        seen_rev.pop(j)
                    if s[j] in seen:
                        seen.pop(s[j])

                prev_i = temp

            seen[ch] = i
            seen_rev[i] = ch
            currSubstringLen += 1

        longestSubstringLen = max(longestSubstringLen, currSubstringLen)

        return longestSubstringLen

# Approach:
# loop through the array keeping two hash tables:
# 1. with character  to index mapping
# 2. with index to character mapping
# also maintain a pointer to starting  point of current substring
# at each step check if curr character is in hast table 1, if it is
# remove all elements upto the current character from both hash tables and set substring start pointer
# to last index where curr character was seen + 1
# two hash tables are used one for O(1) character lookup, and other for corresponding index lookup
# so that all character upto previous index of curr duplicate character can be removed in O(1) time