"""
Problem: Container With Most Water (LeetCode 11)
Approach: Opposite-direction Two Pointers (`l` at 0, `r` at n - 1). Compute
          the area `(r - l) * min(h[l], h[r])`, update `best`, and greedily
          advance the shorter wall inward since moving the taller wall cannot
          increase the limiting height while shrinking width.

Time Complexity: O(n)
Space Complexity: O(1)
"""

def max_area(h):
    l, r, best = 0, len(h)-1, 0
    while l<r :
        # Width = (r - l), height is limited by the shorter line
        best = max(best, (r-l)*min(h[l],h[r]))
        # Move the shorter pointer inward to look for a taller boundary
        if h[l] < h[r]:
            l += 1
        else:
            r -= 1
    return best
