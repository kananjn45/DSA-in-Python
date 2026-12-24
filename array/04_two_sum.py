"""
Problem: Two Sum (LeetCode 1)
Approach: Hash Map lookup. For each element `x`, compute its complement
          `target - x`. If the complement was already seen, return both indices;
          otherwise store `x: index` in `seen`.

Time Complexity: O(n)
Space Complexity: O(n)
"""

# two sum

def two_sum(nums, target):
    seen={}
    for i, x in enumerate(nums):
        partner = target - x
        # Check if the required complement has already been visited
        if partner in seen:
            return [seen[partner], i]
        # Store current value and its index for future lookups
        seen[x]=i

print(two_sum([2,11,7,9],9))
