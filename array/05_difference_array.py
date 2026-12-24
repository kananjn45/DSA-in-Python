"""
Problem: Range Addition / Difference Array
Approach: Use a difference array `diff` of size n + 1 to apply each range update
          [l, r, v] in O(1) time by adding `v` at `l` and subtracting `v` at `r + 1`.
          Then take the prefix sum of `diff` to build the final array.

Time Complexity: O(q + n) where q is the number of updates and n is array size
Space Complexity: O(n)
"""

# difference array

def diff_array(n,updates):
    diff=[0]*(n+1)
    # Mark range update boundaries in O(1) per update
    for l, r, v in updates:
        diff[l]+=v
        diff[r+1]-=v

    # Reconstruct the final array using running prefix sum
    out=[]
    run=0
    for i in range(n):
        run+=diff[i]
        out.append(run)
    return out

print(diff_array(5,[[1,3,2]]))
