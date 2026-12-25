"""
Problem: First Missing Positive (LeetCode 41)
Approach: Cyclic Sort (in-place index placement). Place each valid positive
          integer `x` in `[1, n]` at index `x - 1`. The first index `i` where
          `nums[i] != i + 1` gives the smallest missing positive `i + 1`.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# cyclic sort

def in_place(nums):
    n=len(nums)
    for i in range(n):
        # Swap nums[i] into its target index (nums[i] - 1) while in range [1, n]
        while( 1<=nums[i]<=n and nums[nums[i]-1]!=nums[i]):
            j=nums[i]-1
            nums[i], nums[j]= nums[j], nums[i]
    # First index whose value doesn't match i + 1 is the missing positive
    for i in range(n):
        if nums[i] != i+1:
            return i+1
    return n+1

print(in_place([2,4,5,1,-1]))
