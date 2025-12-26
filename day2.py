#select and return thr count of the longest palindromic sustring
s= 'babad'
def check(i,j,s):
    l=i
    r=j-1
    while l<r:
        if s[l]!=s[r]:
            return False
        l+=1
        r-=1
    return True
def longest_palindromic_substring(s):
    for length in range(len(s),0,-1):
    
        for start in range(len(s)-length+1):
    
            if check(start,start+length,s):
    
                return s[start :start+length]#this way we will get the longest faster we wont be checking the substring again and again
            
    
    return False

#print(longest_palindromic_substring(s))

#type two of this question in day 3

'''day2 completed due for day 4'''
