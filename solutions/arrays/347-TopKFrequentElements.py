class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        frequency = dict.fromkeys(nums, 0)
        frequncy_groups = dict()
        answer = list()

        for num in nums:
            frequency[num] += 1

        for key in frequency:
            if frequency[key] not in frequncy_groups:
                frequncy_groups[frequency[key]] = list()
            frequncy_groups[frequency[key]].append(key)

        frequency_groups_sorted = sorted(frequncy_groups.keys(), reverse=True)
        remaining = k # This was actually not needed, I could use k directly

        for frequncy_group in frequency_groups_sorted:
            for num in frequncy_groups[frequncy_group]:
                if k > 0:
                    answer.append(num)
                    k -= 1
                else:
                    break

        return answer

# Use a dict to count frequencies of each number, then group numbers by their frequencies
# then sort the grouped frequencies and from the largest frequency start taking numbers
# downwards (toward lower frequencies) until k elements have been picked.