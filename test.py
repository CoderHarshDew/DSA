
def romanToInt(s: str) -> int:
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
        print("index: ", i, "remaining:", remaining)
        print(f"Total: ", total)
        print("Current letter:", s[i])
        if remaining > 1 and s[i] in subtractInstances and s[i+1] in subtractInstances[s[i]]:
            print("Subtracting")
            total += romanSymbols[s[i+1]] - romanSymbols[s[i]]
            i += 1
            remaining -= 2
            continue
        total += romanSymbols[s[i]]

        remaining -= 1

    return total

t3 = "MCMXCIV"

# print(romanToInt(t3))

for i in range(10):
    if i == 5:
        i += 1
    print(i)