class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        HM = {}
        min_ops = 0

        def ED(i,j):
            if i == len(word1):
                return len(word2) - j

            if j == len(word2):
                return len(word1) - i 

            if (i,j) not in HM:
                if i < len(word1) and j < len(word2):
                    if word1[i] == word2[j]:
                        HM[(i,j)] = ED(i+1,j+1)
                    else:
                        HM[(i,j)] = 1 + min(ED(i+1,j+1), ED(i,j+1), ED(i+1,j))

            return HM[(i,j)]

        min_ops = ED(0,0)
        return min_ops