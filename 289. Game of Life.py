class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """    
        m = len(board)
        n = len(board[0])
        old_board = [row[:] for row in board]
        

        index_pairs = [(0,-1),(0,1), (-1,0),(1,0), (1,1), (-1,-1), (1,-1),(-1,1)]

        for i in range(m):
            for j in range(n):
                dead_count, live_count = 0,0
                for indices in index_pairs:
                    x,y = i + indices[0], j + indices[1]
                    if 0 <= x < m and 0 <= y < n:
                        if old_board[x][y] == 1:
                            live_count += 1
                        else:
                            dead_count += 1

                if board[i][j] == 1:
                    if live_count < 2 or live_count > 3:
                        board[i][j] = 0
                else:
                    if live_count == 3:
                        board[i][j] = 1