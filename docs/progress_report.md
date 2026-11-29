# Week 1

I solved 6 problems in total: 1, 217, 1480, 1929, 412, 242.

I have  listed those problem with whome I struggled the ones I solved with  ease are not listed below:

For 1 I struggled a bit, I knew doing brute  force would reach O(n^2) and did not  want to do it, then looked at  the hint 1 in LeetCode, it suggested go with brute force and I did, later I looked at your hint and went ahead to use a dict. But after that I was still confused and mistook that finding the index of x (x = target - nums[i], and x is in nums) would increase the complexity to O(n^2) again, but it did not it was O(n) as the inner loor runs only once for the case x is in the nums array. Also I had taken the absolute difference of x and target due to misunderstanding, but it got cleared later on.

On problem 412: Wrongly assumed % would return zero when i < 3 or 5 and i % 3 (or 5). Hence, made the code unnecessarily complex. 

The one problem worth mentioning is 242, I solved it in single attempt using by sorting the input strings and comparing  them, but the python has built in sorted() method, so I did not implement it and it became too easy, I need to learn how to  do sorting without it to strenthen my understanding. I tried reaching a different solution but time went up. 

One problem 1929 the story was same, I copied nums (using nums.copy() ) and appened every number  in nums to it, but python lists are resizeable, in case of other language I'd need to resize them manually, as such I personally think this needs some strengthening, so that I can better understand things.

I looked at hints on problem 1 and 412, in case of latter, I did it after  solving it myself and improved my solution.

The one by far I felt was hardest was problem 1, and the easiest was 217.

---