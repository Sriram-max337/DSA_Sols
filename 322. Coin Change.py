class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        HM = {}

        def count_coins(x):
            if x == 0:
                return 0
            
            if x < 0:
                return float("inf")

            if x not in HM:
                HM[x] = float("inf")
                for coin in coins:
                    HM[x] = min(HM[x], 1+count_coins(x-coin))

            return HM[x]
        res = count_coins(amount)
        return res if res != float("inf") else -1