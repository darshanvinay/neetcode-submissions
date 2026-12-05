class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid = {']': '[', ')': '(', '}': '{'}

     

        for i in s:
            if i in valid:
                if not stack or stack.pop() != valid[i]:
                    return False
            else:
                stack.append(i)

        return not stack