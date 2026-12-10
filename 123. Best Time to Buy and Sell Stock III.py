import sys

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        n = len(prices)
        if n < 2:
            return 0

        HM = {}
        HM2 = {}

        def best_second(i):
            if i == n - 1:
                return 0, prices[i]
            if i not in HM2:
                next_profit, next_max = best_second(i + 1)
                max_sell = max(prices[i], next_max)
                HM2[i] = (max(next_profit, max_sell - prices[i]), max_sell)
            return HM2[i]

        def StockIII(prev, curr, trans):
            if trans == 1:
                return best_second(prev)[0]
            if curr >= n or trans == 2:
                return 0

            if (prev, curr, trans) not in HM:
                if prices[curr] > prices[prev]:
                    HM[(prev, curr, trans)] = max(
                        (prices[curr] - prices[prev]) + StockIII(prev=curr, curr=curr + 1, trans=trans + 1),
                        StockIII(prev, curr=curr + 1, trans=trans),
                    )
                else:
                    HM[(prev, curr, trans)] = StockIII(prev=curr, curr=curr + 1, trans=trans)

            return HM[(prev, curr, trans)]

        return StockIII(0, 1, 0)