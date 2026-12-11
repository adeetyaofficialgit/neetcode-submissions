class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for t in tokens:
            if(t not in {'+', '-', '*', '/'}):
                stack.append(t)
            else:
                num1 = stack.pop()
                num2 = stack.pop()
                if(t == '+'):
                    num3 = int(num1)+int(num2)               
                elif(t== '-'):
                    num3 = int(num2)-int(num1)             
                elif(t=='*'):
                    num3 = int(num1)*int(num2)
                elif(t=='/'):
                    num3 = int(int(num2)/int(num1))
                stack.append(num3)
        return int(stack[0])