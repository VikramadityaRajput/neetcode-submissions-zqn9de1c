class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        #they cant share a column or row so use a set of 0 to n-1
        #set for diagonals is a bit tricky to track
        #checking if on the same diagonal means if row - col is the same value#
        # on a negative diagonal is r - c is constant, but for positive its r + c is constant
        col = set()
        posDiag = set() # r - c
        negDiag = set() # r + c

        res = []
        board = [["."] * n for _ in range(n)]

        def backtrack(r):
            if r == n: #if youve reached the last row then add the valid board to result
                copy = ["".join(row) for row in board]
                res.append(copy)
                return board
            for c in range(n): 
                if c in col or r + c in posDiag or r - c in negDiag: #if invalid position
                    continue
                col.add(c) #add all the values to the sets and call on next row
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = "Q"

                backtrack(r + 1)
                #undo and cleanup to try another iteration 
                col.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = "."
        backtrack(0)
        #now result has the values
        return res
