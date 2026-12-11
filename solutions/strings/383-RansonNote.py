class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        d1 = dict.fromkeys(ransomNote, 0)
        d2 = dict.fromkeys(magazine, 0)

        ransomNote = sorted(ransomNote)
        magazine = sorted(magazine)

        l = ransomNote[0]
        d1[l] += 1
        for i in range(1, len(ransomNote)):
            if l == ransomNote[i]:
                d1[l] += 1
            else:
                l = ransomNote[i]
                d1[l] += 1

        k = magazine[0]
        d2[k] += 1
        for j in range(1, len(magazine)):
            if k == magazine[j]:
                d2[k] += 1
            else:
                k = magazine[j]
                d2[k] += 1

        for key in d1:
            if key not in d2 or d1[key] > d2[key]:
                return False

        return True

# Approach 1 is to use dicts and sorted strings to count the number of letters in the strings.
# By comparing if for letter l exists in both string and count of l in magazine is greater than
# in ransomNote we can confirm that  ransomNote can be created from magazine.

    def canConstruct2(self, ransomNote: str, magazine: str) -> bool:
        d1 = dict.fromkeys(ransomNote, 0)
        d2 = dict.fromkeys(magazine, 0)

        for c1 in ransomNote:
            d1[c1] += 1

        for c2 in magazine:
            d2[c2] += 1

        for k in d1:
            if k not in d2 or d1[k] > d2[k]:
                return False

        return True

# Approach 2, use a dict to keep count of number of character in each string and compare them.
