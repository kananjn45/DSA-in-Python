"""
Problem: Product of Array Except Self (LeetCode 238)
Approach: Two-pass prefix and suffix products without using division.
          First pass stores product of all elements to the left of index i.
          Second pass multiplies by product of all elements to the right of index i.

Time Complexity: O(n)
Space Complexity: O(1) extra space (excluding the output array)
"""

# product of array except self

def product_except_self(nums):
    n=len(nums)
    out=[1]*n

    # Left pass: out[i] holds product of elements strictly to the left of i
    left=1
    for i in range(n):
        out[i]*=left
        left *= nums[i]

    # Right pass: multiply out[i] by product of elements strictly to the right of i
    right=1
    for i in range(n-1,-1,-1):
        out[i] *= right
        right *=nums[i]
    return out

print(product_except_self([3,2]))
