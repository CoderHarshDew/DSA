class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        d1 = dict()
        d2 = dict()

        for index, (ch1, ch2) in enumerate(zip(s, t)):
            if ch1 not in d1:
                d1[ch1] = list()
            if ch2 not in d2:
                d2[ch2] = list()
            d1[ch1].append(index)
            d2[ch2].append(index)

        return list(d1.values()) == list(d2.values())

# Approach is to use a dict to group indices of same elements for both strings
# Comparing the values we can if we find the two to be identical we can say a mapping is possible
# else it isn't
# as index grouping is done in a single loop and comparison of values has n comparisons
# the time complexity is O(N)
