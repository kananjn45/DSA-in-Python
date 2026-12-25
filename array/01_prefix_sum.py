"""
Problem: Prefix Sum & Range Sum Query (1D) 
Approach: Precompute a 1-indexed prefix sum array so any range sum [l, r]
          can be answered in O(1) time using pre[r + 1] - pre[l].

Time Complexity:
    - build_prefix: O(n)
    - range_sum: O(1)
Space Complexity: O(n) for the prefix sum array
"""

# prefix sum

def build_prefix(nums):
    # pre[i] stores the sum of the first i elements (nums[0..i-1])
    pre = [0]*(len(nums)+1)
    for i, x in enumerate(nums):
        pre[i+1]=pre[i]+x
    return pre

def range_sum(pre, l, r):
    # Sum of elements from index l to r (inclusive)
    return pre[r+1] - pre[l]

nums = [2,4,5,6,7,3,2,5]
print(range_sum(build_prefix(nums), 2,6))
