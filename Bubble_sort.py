array =[9,2,8,5,7,3,6]

def bubble_sort(array):
    n = len(array)
    for i in range(n):
        swapped = False
        for j in range(0,n-i-1):
            if array[j] > array[j+1]:
                array[j],array[j+1] = array[j+1],array[j]
                swapped = True
    return array

print("Original Array:", array)
print("Sorted Array:",bubble_sort(array))