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