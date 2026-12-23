class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = {')' : '(', '}' : '{', ']': '['}

        for char in s:
            if char in '[{(':
                stack.append(char)
            else:
                if len(stack) == 0 or stack[-1] != closeToOpen[char]:
                    return False
                else:
                    stack.pop()

        return len(stack) == 0

            
                                                       
