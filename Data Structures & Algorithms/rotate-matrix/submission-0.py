class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        #at first i thougth i could use some kind of rotation matrix
        #i can just swap the columns and do a transposition
        x = len(matrix) # dimension of the matrix
        temp = 0
        for i in range(x//2):
            for j in range(x):
                temp = matrix[i][j]
                matrix[i][j] = matrix[x - i  - 1][j]
                matrix[x-i-1][j] = temp
        #swap rows
        for i in range(x):
            for j in range(i,x,1): #iterating only over the upper half triangle
                temp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp
                