"""
Problem: Set Matrix Zeroes (LeetCode 73)
Approach: Record all row and column indices containing a 0 using two sets
          (`rows`, `cols`) in a first pass, then zero out any cell whose row
          or column is in those sets in a second pass.

Time Complexity: O(m * n)
Space Complexity: O(m + n) for the row and column sets
"""

def set_zeros(m):
    rows=set()
    cols=set()
    # First pass: track all rows and columns that contain a zero
    for r in range(len(m)):
        for c in range(len(m[0])):
            if m[r][c]==0:
                rows.add(r)
                cols.add(c)
    # Second pass: zero out marked rows and columns
    for r in range(len(m)):
            for c in range(len(m[0])):
                if r in rows or c in cols:
                    m[r][c]=0
    return m

print(set_zeros([[1,1,1],[1,0,1],[1,1,1]]))
