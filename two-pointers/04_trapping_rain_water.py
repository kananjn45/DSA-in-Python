"""
Problem: Trapping Rain Water (LeetCode 42)
Approach: Opposite-direction Two Pointers (`l`, `r`) tracking running left
          and right maximum heights (`lmax`, `rmax`). Advance the pointer with
          the smaller height, since water trapped at that side is bounded by
          its own running max.

Time Complexity: O(n)
Space Complexity: O(1)
"""

# LC 42 - trapping rain water

def trap_water(h):
    l, r = 0, len(h)-1
    lmax = rmax = water = 0
    while l<r :
        # Process the shorter side; its water level is bounded by lmax (or rmax)
        if h[l] < h[r]:
            lmax = max(lmax, h[l])
            water += (lmax - h[l])
            l += 1
        else:
            rmax = max(rmax, h[r])
            water += (rmax - h[r])
            r -= 1
    return water
