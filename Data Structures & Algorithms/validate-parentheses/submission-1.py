class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        vb = {"}":"{", "]":"[", ")":"("}


        for c in s:
            if c in vb:
                if stack and stack[-1] == vb[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False                    