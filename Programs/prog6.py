# Find missing number in an array

nums = [1,3,4,5,6,7,8]

def missungNum(nums):
    totalLength = len(nums)+1
    expected_sum = totalLength*(totalLength+1)//2
    actual_sum = sum(nums)
    missing = expected_sum-actual_sum
    return missing    

print(missungNum(nums))
