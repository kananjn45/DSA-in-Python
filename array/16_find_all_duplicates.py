"""
Problem: Find All Duplicates in an Array (LeetCode 442)
Approach: Cyclic Sort (in-place index placement). Place each value `x` in
          `[1, n]` at index `x - 1` by swapping until it is at its target
          position or a duplicate is already there. Any index `i` where
          `nums[i] != i + 1` holds a duplicate value.

Time Complexity: O(n)
Space Complexity: O(1) extra space (excluding the output list)
"""

def number_appearing_twice(nums):
    out=[]
    i=0
    # Cyclic sort: place each value at index (value - 1)
    while(i<len(nums)):
        j=nums[i]-1
        if nums[i] != nums[j] :
            nums[j], nums[i] = nums[i], nums[j]
        else:
            i+=1
    # Collect values that are not at their expected index i + 1
    for i in range(len(nums)):
        if nums[i] != i+1 :
            out.append(nums[i])
    return out

print(number_appearing_twice([4,3,2,7,8,2,3,1]))
