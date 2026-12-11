class Solution:
    def maxProfit(self, k: int, prices: list[int]) -> int:
        n = len(prices)
        HM = {}

        def StockIV(prev, curr, trans):
            if curr >= n or trans == k:
                return 0

            if (prev, curr, trans) not in HM:
                if prices[curr] > prices[prev]:
                    HM[(prev,curr,trans)] = max((prices[curr] - prices[prev] + StockIV(prev=curr,curr=curr+1,trans=trans+1)),
                                                StockIV(prev,curr=curr+1,trans=trans)) 
                else:
                    HM[(prev, curr, trans)] = StockIV(prev=curr,curr=curr+1,trans=trans)

            return HM[(prev,curr, trans)]


        max_profit = StockIV(0,1,0)
        return max_profit