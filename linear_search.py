array = [10,20,30,40,50,60]

def search (array,target):
    for i in range (len (array)):
        if array[i] == target:
            return i
        
results = (search(array,(60)))
print("Index =", results)