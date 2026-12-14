# Week 1

I solved 6 problems in total: 1, 217, 1480, 1929, 412, 242.

I have  listed those problem with whom I struggled the ones I solved with  ease are not listed below:

For 1 I struggled a bit, I knew doing brute  force would reach O(n^2) and did not  want to do it, then looked at  the hint 1 in LeetCode, it suggested go with brute force and I did, later I looked at your hint and went ahead to use a dict. But after that I was still confused and mistook that finding the index of x (x = target - nums[i], and x is in nums) would increase the complexity to O(n^2) again, but it did not it was O(n) as the inner loor runs only once for the case x is in the nums array. Also I had taken the absolute difference of x and target due to misunderstanding, but it got cleared later on.

On problem 412: Wrongly assumed % would return zero when i < 3 or 5 and i % 3 (or 5). Hence, made the code unnecessarily complex. 

The one problem worth mentioning is 242, I solved it in single attempt using by sorting the input strings and comparing  them, but the python has built in sorted() method, so I did not implement it and it became too easy, I need to learn how to  do sorting without it to strenthen my understanding. I tried reaching a different solution but time went up. 

One problem 1929 the story was same, I copied nums (using nums.copy() ) and appened every number  in nums to it, but python lists are resizeable, in case of other language I'd need to resize them manually, as such I personally think this needs some strengthening, so that I can better understand things.

I looked at hints on problem 1 and 412, in case of latter, I did it after  solving it myself and improved my solution.

The one by far I felt was hardest was problem 1, and the easiest was 217.

---

# Week 2

I solved 7 problems in total: 383, 13, 169, 136, 49, 389, 347

About Various Problems:

For 383, I solved this twice, they took 20 and 6 minutes time  respectively. 
In approach 1 I used dict and sorted strings to 
count the numbers and then compared them to solve the problem.
In the second one I did it without sorting, as I realized that sorting is not needed, 
I can just increment the count of a letter directly via d[ch] instead of sorting it.
I used a hint to solve this one

For 13, I struggled quite a bit, solving it in 42 minutes. At first, I had used the approach 
of using two symbol combination for those special subtraction cases, but it failed. Then I used two dicts
one having each symbol and its numerical value and the other the special subtraction combinations
then using basic math I solved this one.

For 169, I took about  07:33 minutes of time. I used a dict to count the frequencies,
then returned the one with f > (n/2)

For 136, I did it the same as 169, just that this time I returned the num
for which f == 1, this took 03:52 minutes.

For 49, I'll be honest I needed hint to solve this, using previous approaches of counting the  frequencies
I did get the frequencies, but I struggled to group them. 
At first, I thought this is simple just compare the frequency dicts of every string 
and group equal ones, but I was wrong.
Doing so would mean comparing each dict with the other one, resulting in astronomical time complexity.
Then I thought of another approach, conver the string  to a seed, assign each character a numerical value (like a = 1)
then seed = sum(ch_val * ch_f) and group the ones with the same seed, but this was pretty similar to previous approach.
Also, two non-anagram string  could result in the same string, so I scraped the idea. Both the first and second approached were never ran.
Then I looked at hint, that you gave, and created a dict of lists, the keys were sorted version of strings.
Anagram are same once sorted, so I appended them to relevant list, used returned list(dict.keys()).
This took me 27 minutes.

For 389, I took 03:55 minutes of time. Again I counted the frequencies via a dict
and returned the letter for which f[s] was less than f[t] or is it was not in s.

For 347, I needed two days to solve this one, yeah so on the first day, I had plenty of time.
Thinking I can solve it I tried it, and could not solve it, eventually gave up. Did not record the time.
Second day, I solved my first medium question (49) then I got my confidence back and retried it.
This time I solved it in 15 minutes. The problem 49 inspired a lot in me to solve this one. I needed no hint.
The approach was to  Use a dict to count frequencies of each number, then group numbers by their frequencies
then sort the grouped frequencies and from the largest frequency start taking numbers
downwards (toward lower frequencies) until k elements have been picked.

---

# Week 3 

I solved only 5 problems this week: 219, 205, 36, 128 and 238

I solved problem 219 three times. 
1: 
- Approach use a dict and store indices of duplicate elements in a list corresponding to
- that number, then take their abs diff and compare with k, still worst case O(n^2)
- when there are two unique elements in the  list with each having count = n/2

2:
- Approach use a dict and store indices of duplicate elements in a list corresponding to
- that number, then using a sliding  window we check if for two duplicate elements,
- the difference of their indices is <= k.
- Sliding window works as the d always contains pre-sorted list so the diff  of i and i+1 th
- index's elements for d[key] which is the index of duplicate number is always minimum

3: 
- Approach, use a dict to store the last index where a number was seen, at start set each to -1 (when making the dict)
- Then when you see the same number again, compare there diff with k, if less return True
- Takes O(n) time as we loop only once.

The recorded time is 00:22:10 for first solution, the last took only 3.

The next problem, 205, used the following approach:

- Approach is to use a dict to group indices of same elements for both strings
- Comparing the values we can if we find the two to be identical we can say a mapping is possible
- else it isn't
- as index grouping is done in a single loop and comparison of values has n comparisons
- the time complexity is O(N)

It took 00:13:07 minutes to solve

The next problem, 36, was perhaps the most, no let me make a correction here, the second most difficult problem for this week. It took me 58 minutes to solve, below is the relevant note

- Approach, loop through the whole board once. For each element check if it already exists
- in current row, column or box, if yes return False, use dict to make the lookup O(1)
- then as the loop runs only once over the board, if board size is n
- time complexity becomes O(n)

It took me far longer to solve than it should have, for reason that I was trying to figure out a mathematical formula to convert the row i, column j in the input array into a cell inside the box. Had I instead used multiple separate, not-nested loops, and used one variable for each box separately (instead of using one shared variable that resets between boxes), I could have solved this in under 30 minutes.

The next problem is 128, which took 23 minutes.

- Approach, use a set or hashmap for O(1) lookup and identify numbers for which num-1
- does not exist in nums, these numbers are start of a sequence
- Then iteratively check if the next number exists, if yes increment sequence length else
- set ans to whatever is greater

The next problem is 238 which took 1 hour and 3 minutes, again because I was stuck with math. If I had chosen to not meddle with maths that much, I could've solved this in under 30 minutes as well. This was the hardest problem I managed to solve.

- Approach is to make two array of continuous products in both directions (left to right and
- opposite) then take the left product (which is product of all elements in left) and multiply
- it by right product (which is product of all elements in right) which gives the  desired value

However, I attempted one problem and could not ultimately solve it, and looked at the solution in frustration. It was 283. I tried it for 2 days before, looked at hints, still failed and eventually gave up.