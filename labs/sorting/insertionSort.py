def insertion_sort(arr): 
    for i in range(1, len(arr)):
        key = arr[i] 
        j = i-1 

        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1

        arr[j+1] = key

    return arr

arr =[3,4,5,7,6,10,4]
result = insertion_sort(arr)
print("The result: ", result)