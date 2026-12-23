class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l, r = 0,0
        new_str = ""
        w1l = len(word1)
        w2l = len(word2)

        while l < w1l and r < w2l:
           new_str += word1[l]
           new_str += word2[r]
           l += 1
           r += 1

        if w1l > w2l:
           add_str = word1[l:]
           new_str += add_str
        elif w2l > w1l:
           add_str = word2[r:]
           new_str += add_str

        return new_str