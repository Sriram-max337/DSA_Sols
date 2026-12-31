class Solution:
    def sumAndMultiply(self, n: int) -> int:
        if n == 0:
            return 0
        str_n = str(n)
        x = ""
        s = 0

        for i in range(len(str_n)):
            if str_n[i]!='0':
                x+=str_n[i]
            s+=int(str_n[i])

        return int(x)*s