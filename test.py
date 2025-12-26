s = '[{()}]'
stack = []
pairs = {')': '(', '}': '{', ']': '['}
for i in s:
    if i in '{[(':
        stack.append(i)
    elif i in '}])':
        while j != pairs[i]:
            s.pop()
    print(True)

