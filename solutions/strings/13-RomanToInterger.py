class Solution:
    def romanToInt(self, s: str) -> int:
        romanSymbols = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        subtractInstances = {
            "I": ["V", "X"],
            "X": ["L", "C"],
            "C": ["D", "M"]
        }

        total = 0
        remaining = len(s)
        skip_flag = False

        for i in range(len(s)):
            if skip_flag:
                skip_flag = False
                continue
            if remaining > 1 and s[i] in subtractInstances and s[i+1] in subtractInstances[s[i]]:
                total += romanSymbols[s[i+1]] - romanSymbols[s[i]]
                skip_flag = True
                remaining -= 2
                continue
            total += romanSymbols[s[i]]
            remaining -= 1

        return total

# Use hash table or dict to lookup values corresponding to a symbol in O(1) time
# and to check if it's a subtraction instance
# Using conditional logic decide to subtract the current value from the one coming next
# As next value is used once already, use a flag to skip the next iteration
# Use a reverse counter remaining to avoid array index out of bound error