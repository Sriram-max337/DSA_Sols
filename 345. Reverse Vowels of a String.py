class Solution:
    def reverseVowels(self, s: str) -> str:
        lst = list(s)
        l,r = 0, len(s)-1
        vowels = {"A","E","I","O","U", "a","e","i","o","u"}
        HM = {}

        while l < r:
            if s[l] in vowels:
                while r > l:
                    if s[r] in vowels:
                        s[l], s[r] = s[r],s[l]
                        r-=1
                        break
                    r-=1

            l+=1

        return "".join(s)
         