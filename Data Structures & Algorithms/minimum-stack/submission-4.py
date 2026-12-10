class MinStack:

    def __init__(self):
        self.stack = []
        self.minOrder = []
        self.minVal = None
        self.leng = -1
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.leng+=1
        if(self.minVal == None or self.minVal >= val):
            self.minOrder.append(self.minVal)
            self.minVal = val

    def pop(self) -> None:
        rem = self.stack.pop()
        self.leng-=1
        if(rem == self.minVal):
            self.minVal = self.minOrder.pop()

    def top(self) -> int:
        return self.stack[self.leng]
        

    def getMin(self) -> int:
        return self.minVal
        
