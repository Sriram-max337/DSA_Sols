class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n = len(s)
        if numRows == 1 or numRows >= n:
            return s

        zigzag_str = ""
        for i in range(numRows):
            zigzag_str += s[i]
            step1 = 2 * (numRows - i - 1)
            step2 = 2 * i
            idx = i

            for j in range(n):
                step_cycle = step1 if j % 2 == 0 else step2
                
                if step_cycle == 0:
                    continue
                if idx + step_cycle < n:
                    idx += step_cycle
                    zigzag_str += s[idx]
                else:
                    break

        return zigzag_str