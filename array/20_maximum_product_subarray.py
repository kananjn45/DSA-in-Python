"""
Problem: Maximum Product Subarray (LeetCode 152)
Approach: Track both `cur_max` and `cur_min` at each step because multiplying
          by a negative number flips the maximum and minimum products. Update
          both simultaneously and keep the global maximum in `best`.

Time Complexity: O(n)
Space Complexity: O(1)
"""

# LC 152
def product_subarray(nums):
    cur_min = cur_max = best = nums[0]
    for x in nums[1::]:
        # Update both max and min products together before overwriting either
        cur_max, cur_min = max(x, x*cur_max, x*cur_min),min(x, x*cur_max, x*cur_min)
        best = max(cur_max, cur_min, best)
    return best
