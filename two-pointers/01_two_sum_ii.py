"""
Problem: Two Sum II - Input Array Is Sorted (LeetCode 167)
Approach: Opposite-direction Two Pointers (`l` at start, `r` at end). Since
          the array is sorted, increment `l` if `arr[l] + arr[r] < target`,
          decrement `r` if greater, and return when equal.

Time Complexity: O(n)
Space Complexity: O(1)
"""

# LC 167 - Two sum II

def two_sum(arr, target):
    l, r = 0, len(arr)-1
    while l<r :
        sum = arr[l] + arr[r]
        if sum == target :
            return [l,r]
        # Sum too small -> move left pointer right to increase sum
        elif sum < target :
            l += 1
        # Sum too large -> move right pointer left to decrease sum
        else :
            r -= 1
    return []
