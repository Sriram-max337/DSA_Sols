class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        if (len(s1) + len(s2)) != len(s3):
            return False

        HM = {}

        def ils(i,j):
            if i == len(s1) and j == len(s2):
                return True

            if i > len(s1) and j > len(s2):
                return False

            if (i,j) not in HM:
                HM[(i,j)] = False
                if i < len(s1) and s1[i] == s3[i+j]:
                    if ils(i+1,j):
                        HM[(i,j)] = True
                    
                if j < len(s2) and s2[j] == s3[i+j]:
                    if ils(i,j+1):
                        HM[(i,j)] = True

            return HM[(i,j)]

        return ils(0,0)