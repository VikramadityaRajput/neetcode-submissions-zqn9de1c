class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #keep track of the first and last instance of every letter
        FtoL = {}
        for i in range(len(s)):
            if s[i] not in FtoL:
                FtoL[s[i]] = i
            else:
                FtoL[s[i]] = i # the last most value of a given word is stored
        res = []
        j = 0
        while j < len(s):
            idx = FtoL[s[j]]
            i = j
            while i <= idx:
                idx = max(idx, FtoL[s[i]])
                i += 1
            res.append(idx - j + 1)
            j = idx + 1
        return res
        #first leter, iterate over all characters from it to the last
        #appearance of that letter, for all characters in that string
        #whatever is the max of its last appearance is the length of the substr
        #then you start from the next character after that and repeat