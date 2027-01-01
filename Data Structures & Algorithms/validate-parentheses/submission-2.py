class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        braces = {"}":"{", "]":"[",")":"("}

        for b in s:
            if stack and b in braces:
                if stack[-1] == braces[b]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(b)
        return True if not stack else False                     