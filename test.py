def isIsomorphic( s: str, t: str) -> bool:
    d1 = dict.fromkeys(s, 0)
    d2 = dict.fromkeys(t, 0)

    for ch1, ch2 in zip(s, t):
        d1[ch1] += 1
        d2[ch2] += 1

    return list(d1.values()) == list(d2.values())

print(isIsomorphic("egg", "add"))
print(isIsomorphic("paper", "title"))