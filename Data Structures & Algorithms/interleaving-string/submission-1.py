class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        #just try and unweave them and reassemble the original string
        #if we can do that with no extra characters aren't we done
        #branch if the characters are equal
        if len(s1) + len(s2) != len(s3):
            return False

        memo = {}

        def dfs(i, j):
            if i == len(s1) and j == len(s2):
                return True
            if (i, j) in memo:
                return memo[(i, j)]

            k = i + j
            res = False
            #because of the recursive implementaition if theyre the same we branch off
            if i < len(s1) and s1[i] == s3[k] and dfs(i + 1, j):
                res = True #equal to first string
            if j < len(s2) and s2[j] == s3[k] and dfs(i, j + 1):
                res =  True #equal to second string
            memo[(i, j)] = res
            return res # if none of the cnonditions were achieved
        
        return dfs(0,0)

