class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid = {']': '[', ')': '(', '}': '{'}

        if len(s) % 2 != 0:
            return False

        for i in s:
            if i in valid:
                if not stack or stack.pop() != valid[i]:
                    return False
            else:
                stack.append(i)

        return not stack