class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        HM = {}

        last = {}
        prev = [-1] * n
        for idx, char in enumerate(s):
            prev[idx] = last.get(char, -1)
            last[char] = idx

        def Appeal(i):
            if i == 0:
                return 1

            if i not in HM:
                HM[i] = (i - prev[i]) + Appeal(i-1)

            return HM[i]

        appeal = 0
        for i in range(n):
            appeal += Appeal(i)
        return appeal