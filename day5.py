#linked nodes
class lnkedlist():
    def __init__(self):
        self.head = None
    class Node():
        def __init__(self,val,nxtnode = None):
            self.val = val
            self.nxtnode = nxtnode
    def append_at_end(self,val):
        new_node = self.Node(val)
        if self.head:
            temp = self.head
            while temp.nxtnode:
                temp = temp.nxtnode
            temp.nxtnode = new_node
        else:
            self.head = new_node
    def print_ll(self):
        if not self.head:
            return
        temp = self.head
        while temp:
            print(temp.val)
            temp = temp.nxtnode
        print(None)
    def rev1(self):#using prev
        if not self.head:
            return
        prev = None
        temp = self.head
        while temp:
            nxt = temp.nxtnode
            temp.nxtnode= prev
            prev = temp
            temp = nxt
        self.head = prev
    def rev2(self,h):
        if h is None:
            return
        self.rev2(h.nxtnode)
        print((h.val))
    def mergeTwoLists(self,list1, list2):
    # 1. Create the Dummy and the Tail
        dummy = self.Node(None)
        tail = dummy

        # 2. Loop while BOTH lists have nodes remaining
        while list1 and list2:
            # COMPARE: Which value is smaller?
            if list1.val < list2.val:
                # Attach list1 node to the tail
                tail.nxtnode = list1
                # Move list1 forward
                list1 = list1.nxtnode
            else:
                # Attach list2 node to the tail
                 # <--- FILL THIS IN
                tail.nxtnode = list2
                list2 = list2.nxtnode
                 # <--- FILL THIS IN

            # Move the tail forward (so we are ready for the next node)
            tail = tail.nxtnode

        # 3. CLEANUP: One list is probably not empty yet. 
        # Attach the remaining chain to the end.
        if list1:
            tail.nxtnode = list1
        elif list2:
            tail.nxtnode = list2

        return dummy.nxtnode  
ll = lnkedlist()
ll2 = lnkedlist()
ll.append_at_end(1)
ll.append_at_end(2)
ll.append_at_end(3)
for i in range(5):
    ll2.append_at_end(i)
merged_list = ll.mergeTwoLists(ll.head,ll2.head)
result = lnkedlist()
result.head = merged_list
result.print_ll()
ll.print_ll()


