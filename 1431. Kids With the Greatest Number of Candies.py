class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        n = len(candies)
        bool_arr = []
        max_candies = max(candies)

        bool_arr = [c + extraCandies >= max_candies for c in candies]
        return bool_arr