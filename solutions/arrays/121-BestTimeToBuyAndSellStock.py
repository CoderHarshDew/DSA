class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        mProfit = 0
        lowest_price = prices[0]

        n = len(prices)

        for i in range(1, n):
            if prices[i] < lowest_price:
                lowest_price = prices[i]

            currProfit = prices[i] - lowest_price
            mProfit = max(mProfit, currProfit)

        return mProfit

# Approach: keep record of the lowest price you have seen so far, moving forward from its corresponding index
# calculate profit for each index and set the maximum profit as mProfit
# if a price below lowest_price is encountered, change the lowest price