#longest palindromic
#type 1
def check(i,j,s):
    l = i
    r = j-1
    while l<r:
        if s[l]!=s[r]:
            return False
        l+=1
        r-=1
    return True
def longest_palindromic_1(s):
    for length in range(len(s),0,-1):
        for start in range(len(s)-length+1):
            if check(start,length+start,s):
                    return s[start:length+start]
    return False
#type 2
def longest_palindromic_2(s):
    #odd traversing
    res = ' '
    reslen=0
    for i in range(len(s)):
        l,r=i,i
        while l>=0 and r<len(s) and s[l]==s[r]:
            if (r-l+1)>reslen:
                res=s[l:r+1]
                reslen = r-l+1
            l-=1
            r+=1
            #even traversing
    for i in range(len(s)):
        l,r=i,i+1
        while l>=0 and r<len(s) and s[l]==s[r]:
            if r-l+1 >reslen:
                res = s[l:r+1]
                reslen=r-l+1
            l-=1
            r+=1
    return [res,reslen]
#print(longest_palindromic_2('abbababccba'))

#day1 recap

#q1 two sum
def two_sum(arr,target):
    a = []
    dic = {}
    for i in range(len(arr)):
        compliment = target - arr[i]
        if compliment in dic:
            a.append(dic[compliment])
            a.append(i)
            return a
        dic[arr[i]] = i
print(two_sum([3,3,1,2],6))

#check if the given string contaitns any duplicates or not
def dup_check(s):
    no_dup = set(s)
    return len(no_dup) == len(s)       


#check anagram
#type 1
def anagram(s,t):
    dic1={}
    for i in range(len(s)):
        if s[i] not in dic1:
            dic1[s[i]] = dic1.get(s[i],0)+1
    for i in range(len(t)):
        if t[i] not in dic1:
            return False
        dic1[t[i]]-=1
    return not all(dic1.values()) 
'''all function returns true only if all the values in the iterable are true'''
#print(anagram('malam','malam'))
#type2
def anagram2(s,t):
    from collections import Counter as co
    return co(s) == co(t)
print(anagram2('malam','malam'))   

    
'''day 3 completed'''


         