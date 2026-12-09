class Solution:
    def maximalSquare(self, matrix: list[list[str]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        HM = {}

        def MS(i,j):
            if i < 0 or i >= m or j < 0 or j >= n:
                return 0

            if (i,j) not in HM:
                if matrix[i][j] == "1":
                    HM[(i,j)] = 1 + min(MS(i+1,j), MS(i,j+1),MS(i+1,j+1))
                else:
                    HM[(i,j)] = 0

            return HM[(i,j)]

        max_area = 0
        for x in range(m):
            for y in range(n):
                if matrix[x][y] == "1":
                    max_area = max(max_area, MS(x,y))

        return max_area ** 2