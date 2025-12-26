#two sum 
def twosum(arr,target):
    dic = {}
    a = []
    for i in range(len(arr)):
        compliment = target-arr[i]
        if compliment in dic:
            a.append(dic[compliment])
            a.append(i)
            return
        dic[arr[i]] = i
arr = [2,7,10,11]


#2 give true  if any value is not distinct else false
def dup_check(arr):
    s = set(arr) 
    return not len(arr)==len(s)
(dup_check([1,2,3,4,4]))


#3 check if the anagram exists
def anagram(s,t):
    dic={}
    for i in range(len(s)):
        print(s[i])
        dic[s[i]]= dic.get(s[i],0)+1
    
    for i in range(len(t)):
        if t[i] not in dic:
            return False
        dic[t[i]]-=1
    return not all(dic.values())
    
#print(anagram('anagram','nagaram'))

#4 check the longest sequence input = [100,9,4,5] ouput[2] 4 and then 5 
    numset = set(s)
    longest = 0
    for i in numset:
        if i-1 not in numset:
            length = 0
            while i+length in numset:
                length+=1
        longest = max(longest,length)
    return longest



#5 return the count of longest substring(abcabcbb) has count 3 because we will be using the window frame method)
def longest_substring(s):
    left = 0
    right = 0
    a= set()
    longest = 0
    while right<len(s):
        if s[right] not in a:
            a.add(s[right])
            right+=1
        else:
            a.remove(s[left])
            left+=1
        longest = max(longest,len(a))
        
    return longest,a
#print(longest_substring('dvdf'))


'''day 1 completed day 3 due for day 5'''