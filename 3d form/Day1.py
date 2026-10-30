class node:
  def __init__(self,val):
    self.val = val
    self.next = None
    self.prev = None
class linked_list:
  def __init__(self,center_head = None):
    self.head = center_head
    self.tail = None
  def append(self,val):
    new_node = node(val)
    current_node = self.head
    if not current_node:
      self.head = new_node
      return
    while current_node.next:
      current_node = current_node.next
      current_node.next = new_node
    current_node.next = new_node
      
  def prepend(self,val):
    new_node = node(val)
    if not self.head:
      self.head = new_node
      return
    current_node = self.head
    while current_node.prev:
      current_node = current_node.prev
    current_node.prev = new_node
  
  
  #TO DISPLAY 
  def show(self,val = True,count = False):
    if val:
      if not self.head.prev:
        print('the back is empty')
        return
      self.__unwind_helper(self.head.prev)
      print('None',end = '->')
    if val:
      if self.head:
        current_node = self.head
        while current_node:
          print(current_node.val,end = '->')
          current_node = current_node.next
        print(None)
      else:
        print('The list is empty')
    if count:
      if self.head:
        current_node = self.head
        c = 0
        while current_node:
          c+=1
          current_node = current_node.next
        current_node = self.head.next
        while current_node:
          c+=1
          current_node = current_node.prev
          
          
        print(f'the number of elements is {c}')
      else:
        print('The list is empty')
  def showback(self,val = True,count = False):
    if val:
      if not self.head.prev:
        print('the back is empty')
        return
      self.__unwind_helper(self.head.prev)
      print('None')
  #for recursive recursive
  def __unwind_helper(self,node):
    if node is None:
      return
    print(node.val,end = '<-')
    self.__unwind_helper(node.prev)
  def showfront(self,val = True,count = False):
    if val:
      if self.head:
        current_node = self.head
        while current_node:
          print(current_node.val,end = ' >')
          current_node = current_node.next
        print(None)
      else:
        print('The list is empty')
l = linked_list()
l.append(68)
l.append(69)
l.prepend(67)
l.showback()