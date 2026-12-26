"""
Problem: Find All Numbers Disappeared in an Array (LeetCode 448)
Approach: Cyclic Sort (in-place index placement). Place each value `x` in
          `[1, n]` at index `x - 1` by swapping until it matches or is a
          duplicate. Then collect every `i + 1` where `nums[i] != i + 1`.

Time Complexity: O(n)
Space Complexity: O(1) extra space (excluding the output list)
"""

#missing number

def missing_number(nums):
    i=0
    out=[]
    # Cyclic sort: place each number at its target index (nums[i] - 1)
    while i<len(nums):
        j=nums[i]-1
        if nums[j]!=nums[i]:
            nums[i], nums[j]=nums[j], nums[i]
        else:
            i+=1
    # Indices not holding i + 1 correspond to missing numbers
    for i in range(len(nums)):
        if nums[i]!=i+1:
            out.append(i+1)
    return out

print(missing_number([3,1,3,5,5]))
