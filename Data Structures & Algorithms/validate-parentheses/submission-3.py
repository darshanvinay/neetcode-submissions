class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        
        valid={
            ']':'[',
            ')':'(',
            '}':'{'
        }

        for i in s:
            if i not in valid:
                stack.append(i)

            if i in valid:
                if not stack:
                    return False
                if stack.pop() != valid[i]:
                    return False

        return not stack