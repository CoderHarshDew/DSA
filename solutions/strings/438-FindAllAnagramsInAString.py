class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        def isAnagram(d1: dict, d2: dict) -> bool:
            for k in d1:
                if not k in d2 or d1[k] != d2[k]:
                    return False
            return True

        k = len(p)
        n = len(s)
        anagrams = list()
        last_index = 0
        anagram_flag = False

        d1 = dict.fromkeys(p, 0)
        d0 = d1.copy()
        d2 = d0.copy()

        for ch in p:
            d1[ch] += 1

        for i in range(n):
            if not s[i] in d1:
                last_index = i + 1
                d2 = d0.copy()
                anagram_flag = False
                continue
            d2[s[i]] += 1

            if i == k + last_index - 1:
                if isAnagram(d1, d2):
                    anagrams.append(last_index)
                    anagram_flag = True
                continue

            if i >= k + last_index:
                last_char = s[last_index]
                d2[last_char] -= 1
                last_index += 1
                if anagram_flag:
                    if last_char == s[i]:
                        anagrams.append(last_index)
                    else:
                        anagram_flag = False
                elif isAnagram(d1, d2):
                    anagrams.append(last_index)
                    anagram_flag = True

        return anagrams

# Approach:
# use a function of dict comparison to check if two strings are anagram (it takes dictionaries corresponding to the two)
# use three dictionaries, one two keep character count of second string (d1), one for substring (d2) and one to reset the substring one (d0)
# loop through the first string s and at each step check
# if current character is not in p (second string), reset d2, flag and push the starting index of substring to i + 1 so the new substring starts after the current character
# add the current character to substring
# when current substring becomes as long as p, check if they are anagram, if they are store the starting index of current substring in anagrams and set the flag to True, and continue to next iteration
# from now on, remove the starting character from substring and add the current one, if they are same and flag is true, it  means string  is still anagram so add last_index
# if the two characters are different when flag is True, the anagram breaks so reset  the flag
# when flag is not set, just check if the substring is anagram of p, if it is, add starting of substring to anagram and set the flag