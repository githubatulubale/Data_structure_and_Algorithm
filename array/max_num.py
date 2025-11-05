def max_number(arr):
    max = arr[0]
    for i in range(1,len(arr)):
        if arr[i] > max:
            max = arr[i]

    return max         

arr = [1,2,3,44,5]
print(max_number(arr)) 