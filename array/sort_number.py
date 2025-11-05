def sort_number():
    list1 = [10,20,8,2,3,0]
    for i in range(len(list1)-1):
        for j in range(len(list1)-1):
            if list1[j] > list1[j+1]:
                temp = list1[j]
                list1[j] = list1[j+1]
                list1[j+1] = temp
    return list1

print(sort_number())

