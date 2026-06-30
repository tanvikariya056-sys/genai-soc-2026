# Find a unique element from an array.

def unique_elements(arr):
    unique = set(arr)
    return list(unique)

arr = list(map(int,input("Enter elements seperated by space: ").split()))

result = unique_elements(arr)
print("Unique elements:- " , result)