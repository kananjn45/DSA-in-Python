"""
Problem: Merge Sorted Array (LeetCode 88)
Approach: Backward Two Pointers (`i` at `m - 1`, `j` at `n - 1`, write pointer
          `k` at `m + n - 1`). Fill `a` from the back by picking the larger of
          `a[i]` and `b[j]` so existing elements in `a` are never overwritten.

Time Complexity: O(m + n)
Space Complexity: O(1) in-place
"""

#LC 88

def merge_sorted(a,m,b,n):
    i, j, k = m-1, n-1, (m+n)-1
    # Merge from the back while b still has elements to place
    while j>=0:
        if i>=0 and a[i] > b[j]:
            a[k]=a[i]
            i-=1
        else:
            a[k]=b[j]
            j-=1
        k -=1
