from collections import Counter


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
#print(root.get_height())
#root.print_tree()
#print(are_twins(root,root2))

# Visual:
#    1
#   / \
#  2   3
# / \
#4  5



'''da1 and day3 left'''

#q1 write the function of two sum
def two_sum(arr,target):
    dic = {}
    a = []
    for i in range(len(arr)):
        compliment = target - arr(i)
        if compliment in dic:
            a.append(dic[compliment])
            a.append(i)
            return a
        dic[compliment] = i



#q2 write the functions for duplicates check in the list
def dup_rev(arr):
    s = set(arr)
    return len(s) == len(arr)

#q3 write the functions for anagram check
def anagram(s,t):
    return Counter(s) == Counter(t)
def anagram2(s,t):
    dic={}
    for i in range(len(s)):
        dic[s[i]] = dic.get(s[i],0)+1
    for i in range(len(t)):
        if t[i] not in dic:
            return False
        dic[t[i]]-=1
    return all(dic.values())
#q4 write the function to check the largest number sequnce
'''we check if the n-1 exists and then +1 for each n+1 found giving lenght 0 at each loop initiation'''
def longest_sequence(arr):
    longest = 0
    arr = set(arr)
    for i in range(len(arr)):
        if i-1 not in arr:
            length= 0
            while(i+1) in arr:
                length+=1
                i+=1
            longest = max(length,longest)
    return longest
print(longest_sequence([2,3,4,5,7,1,9]))
#q5 define the fucntion for the longest sub string (use the wide window method to get the max(longest,length))
def longest_substring(s):
    left = 0
    right = 0               
    a = set(s)
    longest = 0
    while right>len(s):
        if s[right] not in a:
            a.add(s[right])
            right+=1
            
        else:
            a.remove(s[left])
            left+=1
        longest = max(longest,len(a))   
    return longest 

'''day3'''
#q1 longest palindromic substring both type1 where we use a helper function check
def check(i,j,s):
    while i<j:
        if s[i] != s[j]:
            return False
        i+=1
        j-=1
    return True
def longest_palindromic_substring1(s):
    longest = 0
    for length in range(len(s),0,-1):
        for start in range(len(s)-length+1):
            if check(start,length+start-1,s):
                longest = max(longest,start+length)
                


#type 2 where we use the wrap around the center method
def longest_palindromic_substring2(s):
    res =''
    reslen = 0
    #odd traversing
    for i in range(len(s)):
        l,r = i,i
        while l>0 and r<len(s) and s[l]==s[r]:
            if r-l+1 > reslen:
                res = s[l:r+1]
                reslen = r-l+1
            l-=1
            r+=1
    #even taversing:
    for i in range(len(s)):
        l,r = i,i+1
        while l>0 and r<len(s) and s[l]==s[r]:
            if r-l+1>reslen:
                res = s[l:r+1]
                relen = r-l+1
            l-=1
            r+=1
    return [res,reslen]