class Solution:
    def secondHighest(self, s: str) -> int:
        HS = set()

        for char in s:
            if char.isnumeric():
                HS.add(int(char))

        if not HS or len(HS) == 1:
            return -1
        else:
            return sorted(HS)[-2]