#Merge Sort

#helper
def merge(left,right):
    a=[]
    i = 0
    j = 0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            a.append(left[i])
            i+=1
        else:
            a.append(right[j])
            j+=1
    while i<len(left):
        a.append(left[i])
        i+=1
    while j<len(right):
        a.append(right[j])
        j+=1
    return a
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    
    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)
    
if __name__ == '__main__':
    print(merge_sort([4,5,3,2,7,8,1]))

