class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        permutationLen = len(s1)
        d1, d2 = dict.fromkeys(s1, 0), dict.fromkeys(s1, 0)
        currSubstring = list()

        for ch in s1:
            d1[ch] += 1

        d2 = d1.copy()

        for i in range(len(s2)):

            if len(currSubstring) == permutationLen:
                d2[currSubstring[0]] += 1
                currSubstring.remove(currSubstring[0])

            if s2[i] in d2:
                d2[s2[i]] -= 1
                currSubstring.append(s2[i])
            else:
                currSubstring = list()
                d2 = d1.copy()
                continue

            flag = False

            for f in d2.values():
                if f != 0:
                    flag = True
                    continue

            if not flag:
                return True

        return False

# Approach
# make 2 hash tables, first is a frequency mapping of characters of s1 and the other is its copy
# now loop through the array, at each step:
# if current substring (sliding window) is smaller in length than s1, just add element and skip to next iteration
# else remove first element in substring and current character to it
# whenever you add an element to substring, subtract its frequency by 1
# whenever you remove an element from substring, increment its frequency by 1
# finally at each step check if all frequencies in hash table 2 are zero, if yes return true
# if at any step you come across a character that's not in the hash table (hence not  in s1)
# reset the hash table (by copying first hash table) and empty the substring ( = list())