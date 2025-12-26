#binary trees
'''binary trees are similar to the doubly linked list but the difference occurs in how we join them '''
class TreeNode():#we will use the stand alone class as each root(tree) gives rise to another tree
    def __init__(self,val,left = None,right=None):
        self.val = val
        self.right = right
        self.left = left
    def print_tree(self,dir='!'):
        print(self.val,dir)
        #if left exists
        if self.left:
            self.left.print_tree(dir = '/')
        #if right exists
        if self.right:
            self.right.print_tree(dir = '\\')
    def invert_tree(self):
        #changing the child of the root given first
        self.right,self.left = self.left,self.right
        if self.right:
            self.right.invert_tree()
        if self.left:
            self.left.invert_tree()
    def get_height(self):
        lefth = self.left.get_height()  if self.left else 0
        righth = self.right.get_height() if self.right else 0
        return 1+max(righth,lefth)
def are_twins(p,q):
    if not p and not q:
        return True
    #if one is empty and other is not
    if not p or not q:
        return False
    if p.val!=q.val:
        return False
    return are_twins(p.left,q.left) and are_twins(p.right,q.right)



# The "Architect" Phase
root = TreeNode(1)
root2 = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
#root.invert_tree()
print(root.get_height())
root.print_tree()
print(are_twins(root,root2))

# Visual:
#    1
#   / \
#  2   3
# / \
#4  5



'''da1 and day3 left'''

#q1 write the function of two sum

#q2 write the functions for duplicates check in the list

#q3 write the functions for anagram check

#q4 write the function to check the largest number sequnce
'''we check if the n-1 exists and then +1 for each n+1 found giving lenght 0 at each loop initiation'''

#q5 define the fucntion for the longest sub string (use the wide window method to get the max(longest,length))

'''day3'''
#q1 longest palindromic substring both type1 where we use a helper function check

#type 2 where we use the wrap around the center method