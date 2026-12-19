class Solution:
    def calculate(self, s: str) -> int:
        n = len(s)
        
        stack = [[0,"","+"]]

        for i in range(n):
            if s[i] == "(":
                stack.append([0,"","+"])

            elif s[i] == ")":
                shit = stack.pop()
                if shit[1]:
                    if shit[2] == "+":
                        shit[0] += int(shit[1])
                    elif shit[2] == "-":
                        shit[0] -= int(shit[1])

                if stack[-1][2] == "+":
                    stack[-1][0] += shit[0]
                elif stack[-1][2] == "-":
                    stack[-1][0] -= shit[0]

            elif s[i] == "+" or s[i] == "-":
                if stack[-1][1]:
                    if stack[-1][2] == "+":
                        stack[-1][0] += int(stack[-1][1])
                    elif stack[-1][2] == "-":
                        stack[-1][0] -= int(stack[-1][1])
                    stack[-1][1] = ""
                stack[-1][2] = s[i]

            elif s[i] == " ":
                continue
            
            else:
                stack[-1][1] += s[i]

        if stack[0][1]:
            if stack[0][2] == "+":
                stack[0][0] += int(stack[0][1])
            elif stack[0][2] == "-":
                stack[0][0] -= int(stack[0][1])

        return stack[0][0]