## Find duplicate elements in an Array

def findDuplicates(arr):
    seen = set()
    duplicate = set()
    for num in arr:
        if  num in seen:
            duplicate.add(num)
        else:
            seen.add(num)
    return list(duplicate)

arr = [1,2,3,4,2,4,6,7,2,9,7]

print(findDuplicates(arr))
