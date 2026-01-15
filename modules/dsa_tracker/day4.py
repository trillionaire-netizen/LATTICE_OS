#stacks  due for day 6
def valid_brackets(s):
    stack = []
    hashmap = {'}':'{',']':'[',')':'('}
    for i in range(len(s)):
        if s[i] in '}])':
            if stack and stack[-1]==hashmap[s[i]]:   
                top= stack.pop()
            else:
                return False
        else:
            stack.append(s[i])         
    return not stack
print(valid_brackets('(((())'))

#minstack
from abc import ABC,abstractmethod

class abs(ABC):
    @abstractmethod
    def __init__(self):
        # Initialize your two stacks here
        pass
    @abstractmethod    
    def push(self, val: int):
        # 1. Push to main stack
        # 2. Logic to push to minStack (Careful with empty stack case!)
        pass
    @abstractmethod   
    def pop(self):
        # Pop from both
        pass

    def top(self):
        # Return top of main stack
        pass
    @abstractmethod
    def getMin(self):
        # Return top of minStack
        pass
class Minstack(abs):
    def __init__(self):
        self.stack = []
        self.minstack = []
    def pop(self):
        self.stack.pop()
        self.minstack.pop()
    def push(self,val:int):
        self.stack.append(val)
        val = min(val,self.minstack[-1] if self.minstack else val)
        self.minstack.append(val)
    def top(self):
        return self.stack[-1]
    def getMin(self):
        return self.minstack[-1]
    
'''day2 completed'''