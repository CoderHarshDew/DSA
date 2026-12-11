class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        answer = dict()

        for s in strs:
            ss = sorted(s)
            st = ""
            ss = st.join(ss)

            if ss not in answer:
                answer[ss] = list()
            answer[ss].append(s)

        return list(answer.values())

# Sort the strings, anagrams become same. Then append a string to a list which has a key
# equal to its sorted version.