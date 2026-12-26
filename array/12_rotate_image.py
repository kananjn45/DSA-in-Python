"""
Problem: Rotate Image (LeetCode 48)
Approach: Transpose the n x n matrix in-place (swap m[i][j] with m[j][i] for
          j > i), then reverse each row to achieve a 90-degree clockwise rotation.

Time Complexity: O(n^2)
Space Complexity: O(1) in-place
"""

#Rotate Spiral

def rotate_image(m):
    n=len(m)
    # Step 1: Transpose the matrix in-place
    for i in range(n):
        for j in range(i+1,n):
            m[i][j], m[j][i] = m[j][i], m[i][j]
    
    # Step 2: Reverse each row
    for row in m:
        row.reverse()
    return m

print(rotate_image([[1,2],[3,4]]))
