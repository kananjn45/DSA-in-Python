"""
Problem: Move Zeroes (LeetCode 283)
Approach: Equi-directional Two Pointers (read/write pointer `w`). Copy all
          non-zero elements to the front in order using `w`, then fill the
          remaining positions from `w` to `len(a) - 1` with 0s in-place.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# LC 283 - move zeros

def move_zeros(a):
    w=0
    # Pass 1: shift all non-zero elements to the front
    for x in a:
        if x!=0:
            a[w]=x
            w+=1
    # Pass 2: fill the remaining tail with zeroes
    for i in range(w, len(a)):
        a[i]=0
