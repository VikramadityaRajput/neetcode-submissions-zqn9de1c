class Solution:
    def solve(self, board: List[List[str]]) -> None:
        #check all the border elements.
        #If its an O, its definitely not surrounded, so make it a temporary T
        #after looping thru the border, change all Os to Xs and all Ts to Os
        rows, cols = len(board), len(board[0])
        def capture(r, c):
            if (r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != 'O'):
                return
            board[r][c] = 'T'
            capture(r+1, c)
            capture(r,c+1)
            capture(r-1, c)
            capture(r, c-1) 
        for r in range(rows):
            for c in range(cols):
                if ((board[r][c] == 'O') and (r in [0, rows - 1] or c in [0, cols - 1])):
                    capture(r, c)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'
        