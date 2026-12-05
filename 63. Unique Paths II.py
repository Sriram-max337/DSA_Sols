class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        HM = {}

        def UP(x,y):
            if x == 0 and y == 0 and obstacleGrid[x][y] != 1: 
                return 1

            if x < 0 or y < 0:
                return 0
            if (x,y) not in HM:
                if obstacleGrid[x][y] != 1:
                    HM[(x,y)] = UP(x-1,y) + UP(x,y-1)
                else:
                    HM[(x,y)] = 0

            return HM[(x,y)]

        no_of_paths = UP(m-1,n-1)
        return no_of_paths