class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        d1 = dict.fromkeys(s, 0)
        d2 = dict.fromkeys(t, 0)

        for c1 in s:
            d1[c1] += 1
        for c2 in t:
            d2[c2] += 1

        for k in t:
            if k not in s or d2[k] > d1[k]:
                return k

# Use dict to implement counting, if k exists in t but not in s or k exists in t more
# times than in s, return k