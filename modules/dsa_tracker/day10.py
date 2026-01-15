'                       RECURSTION ADVANCED'
def subsets(list):
    result_box = []

    def robot(i,current_bag):
        if i == len(list):
            result_box.append(current_bag)
            return
        robot(i+1,current_bag)
        robot(i+1,current_bag + [list[i]])
    robot(0,[])
    return result_box

    
print(subsets([2,8]))
