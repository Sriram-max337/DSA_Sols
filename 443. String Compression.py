class Solution:
    def compress(self, chars: list[str]) -> int:
        idx = 1
        char_count = 1
        up = 0

        while idx < len(chars):
            if chars[idx] == chars[idx-1]:
                char_count+=1
            else:
                chars[up] = chars[idx-1]
                up+=1
                if char_count > 1:
                    for digit in str(char_count):
                        chars[up] = digit
                        up+=1
                char_count = 1

            idx+=1

        chars[up] = chars[-1]
        up+=1
        if char_count > 1:
            for digit in str(char_count):
                chars[up] = digit
                up+=1

        return up