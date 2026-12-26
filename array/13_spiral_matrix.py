"""
Problem: Spiral Matrix (LeetCode 54)
Approach: Boundary simulation using four pointers (`top`, `bot`, `l`, `r`).
          Traverse right along `top`, down along `r`, left along `bot` (if
          `top <= bot`), and up along `l` (if `l <= r`), shrinking bounds after
          each pass.

Time Complexity: O(m * n)
Space Complexity: O(1) extra space (excluding the output list)
"""

#spiral order

def spiral_order(m):
    res=[]
    top, bot, l, r = 0, len(m)-1, 0, len(m[0])-1
    while top<=bot and l<=r :
        # Traverse top row left -> right
        for j in range (l, r+1):
            res.append(m[top][j])
        top+=1
        # Traverse right column top -> bottom
        for i in range(top, bot+1):
            res.append(m[i][r])
        r-=1
        # Traverse bottom row right -> left
        if top<=bot:
            for j in range(r, l-1, -1):
                res.append(m[bot][j])
            bot-=1
        # Traverse left column bottom -> top
        if l<=r:
            for i in range(bot, top-1, -1):
                res.append(m[i][l])
            l+=1
    return res

print(spiral_order([[1,2,3],[4,5,6],[7,8,9]]))
