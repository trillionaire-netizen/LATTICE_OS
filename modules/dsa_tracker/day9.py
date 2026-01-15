'''                 STACKS                  '''
class webbrowser:
    def __init__(self):
        self.history = []
        self.current_page = None
    
    def visit(self,url):
        if self.current_page:
            self.history.append(self.current_page)
        self.current_page = url
    def back(self):
        x = self.history.pop()
        self.current_page = self.history[-1]
    def peek(self):
        for i in self.history:
            print(i)




'''             QUEUE'''


from collections import deque

# 1. Create a Queue
printer_line = deque()

# 2. ENQUEUE (Add to the right/back)
printer_line.append("Document 1")
printer_line.append("Document 2")
printer_line.append("Document 3")

print(f"Waiting: {printer_line}")

# 3. DEQUEUE (Remove from the left/front)
# Note: We use popleft(), not pop()!
completed = printer_line.popleft()

print(f"🖨️ Printing: {completed}")
print(f"Remaining: {printer_line}")


#q1 make a text edittor with a undo button

class text_editor:
    def __init__(self):
        self.prev = []
        self.current= ''
    def input(self,string):
        self.prev.append(self.current)
        self.current  = self.current+ ' ' + string
        
        
    def undo(self):
        if not self.prev:
            print("This is the beginning")
            return
        self.current = self.prev.pop()
        print(f'start typing from {self.current}')

text = text_editor()
x = print('Start type undo to go back \n')
while True:
    x = input('enter\n')
    if 'undo' in x:
        text.undo()
    else:
        text.input(x)
    

