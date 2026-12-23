class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        corresponding = {')' : '(', '}' : '{', ']': '['}

        for char in s:
            if char in '[{(':
                stack.append(char)
            else:
                if len(stack) == 0:
                    return False
                
                top = stack.pop()
                if top != corresponding[char]:
                    return False

        return len(stack) == 0

            
                                                       
