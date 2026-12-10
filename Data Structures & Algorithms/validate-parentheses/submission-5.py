class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        for l in s:

            if(l == '[' or l == '{' or l == '('):
                stack.append(l)
            elif(l == ']'):
                if(len(stack) == 0 or stack.pop() != '['):
                   return False 
            elif( l == '}'):
                if(len(stack) == 0 or stack.pop() != '{'):
                    return False
            elif(l == ')'):
                if(len(stack) == 0 or stack.pop() != '('):
                    return False
        if(len(stack) != 0):
            return False

        return True