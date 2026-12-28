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

---

# Week 4

Problems Solved: 283, 125, 27, 26, 167, 11, 15
Timings: 05:32, 27:17, 04:03, 54:54, 17:11, 54:09, 01:15:06

To redo_list: 283, 26, 11, 15

Approach for 283:
- use two pointers, the first one stores location of first zero (which needs to be swapped)
- The second one traverses the array
- When the second one finds a non-zero element, swap elements at both pointers
- However, if both pointers point to same number, skip, if the number is non-zero, increase both pointers, one manually one by loop

Approach for 125: 
- Approach first remove all non-alnum character
- use two pointers to traverse the array from both direction (front and back)
- compare each character in lowercase, if mismatch found not palindrome
- you perform operations on the  magnitude of n when removing non-alnum characters
- and traverse with pointer comparison until half point of the array
- so time complexity is O(n), space complexity is O(n) if you store the non-alnum string separately
- This one took longer because I spent 10 minutes configuring my IDE to not autocomplete the code

Approach for 27:
- Approach, use two pointers, first stores location of first element == val
- the second traverses the array
- when second finds an element != val, swap them
- when both pointer point at same number and it is not val, increment first pointer
- at each swap (or when both pointer same and != val) increment counter k

Approach for 26:
- approach, use two pointers, one points at index before which only distinct numbers stay
- the other traverses the array
- use a third variable to store the last correct number
- now every time you see a new unique (behind whom is a different element) which is larger than last correct number
- move it to index before which every distinct number exists, increment distinctBefore pointer
- and set lastCorrectNum to this new unique number
- we use lastCorrectNum so that we don't accidentally consider a duplicate number as unique
- The loop runs only once so its O(n) time and solution uses fixed number of variables so O(1) space

Approach for 167:
- Approach use two pointers to traverse the array from both ends
- from the front, calculate  the difference of current number  and target
- decrease the rear traverse pointer by one until the current number from back becomes less than
- the difference of current front number and target
- when a number matching the difference is found return their 1 based index

Approach for 11: 
- approach using two pointers traverse the array from  both direction, moving the pointer
- with smaller height inwards towards the center.
- at each step calculate the area and store the max as mArea
- return mArea at the end

Approach for 15:
- Approach, sort the array so we know where which kind of (greater and smaller) numbers will be
- fix a number at index i (after skipping its duplicates)
- traverse the  array using two pointers one from array rear and other from i+1 th  index
- calculate total, if it's less than -nums[i] move pointer j (the  one initialized as i+1) up
- if total is greater than -nums[i] move pointer k (rear pointer) inwards.
- doing so means adding a greater number if total is smaller and adding a smaller number if its
- greater
- when an exact match is found add it to solution and then skip all duplicates of nums[j] and
- nums[k]

Additional Hints:
- For most two pointer problems, I knew the general idea, that I need to use two pointer to traverse the array, changing each when specific conditions are met. However, I could just not implement it, that took me a while, you could say, I knew the theory but not the application, as such I had to look at hints and even solutions, most of what the hints told me were already in my brain. 

---

# Week 5:

Problems Solved: 121, 643, 3, 567, 424
Time Taken: : 28:07, 05:19, 29:56, 01:02:00, 52:07
To Redo List: 424

Approach for 121:
- Approach: keep record of the lowest price you have seen so far, moving forward from its corresponding index
- calculate profit for each index and set the maximum profit as mProfit
- if a price below lowest_price is encountered, change the lowest price

Approach for 643:
- Approach, first calculate the total of first k elements and store its average
- then, loop through the array, subtract the first element in the subarray from total and adding the next element to it
- at each step, divide total by k, and store the maximum

Approach for 3:
- Approach:
- loop through the array keeping two hash tables:
- 1. with character  to index mapping
- 2. with index to character mapping
- also maintain a pointer to starting  point of current substring
- at each step check if curr character is in hast table 1, if it is
- remove all elements upto the current character from both hash tables and set substring start pointer
- to last index where curr character was seen + 1
- two hash tables are used one for O(1) character lookup, and other for corresponding index lookup
- so that all character upto previous index of curr duplicate character can be removed in O(1) time

Approach for 567:
- Approach
- make 2 hash tables, first is a frequency mapping of characters of s1 and the other is its copy
- now loop through the array, at each step:
- if current substring (sliding window) is smaller in length than s1, just add element and skip to next iteration
- else remove first element in substring and current character to it
- whenever you add an element to substring, subtract its frequency by 1
- whenever you remove an element from substring, increment its frequency by 1
- finally at each step check if all frequencies in hash table 2 are zero, if yes return true
- if at any step you come across a character that's not in the hash table (hence not  in s1)
- reset the hash table (by copying first hash table) and empty the substring ( = list())

Approach for 424:
- Approach
- Use a sliding window and hash table
- two pointers j and i point to start and end of the string, i keeps moving via for the loop
- at each step check if a given window is valid, its valid if window size - mFreq <= k
- window size is given by i - j + 1
- if its invalid, decrement frequency of element at index j and move j up by one1
- at each step take the maximum of ans and window size (after confirming its valid)
- return ans

This went to redo list as I could not figure out how to define the window size.