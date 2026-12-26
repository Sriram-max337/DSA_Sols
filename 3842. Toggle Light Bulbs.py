class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        bulbs_turned_on = []

        c = Counter(bulbs)

        for key, val in c.items():
            if val % 2 != 0:
                bulbs_turned_on.append(key)

        bulbs_turned_on.sort()
        return bulbs_turned_on