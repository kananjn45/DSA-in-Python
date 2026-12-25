"""
Problem: Sort Colors / Dutch National Flag Algorithm (LeetCode 75)
Approach: Three-pointer in-place partitioning (`lo`, `mid`, `hi`).
          - `0`s go before `lo`
          - `1`s stay between `lo` and `mid`
          - `2`s go after `hi`

Time Complexity: O(n) single pass
Space Complexity: O(1) in-place
"""

# dutch flag

def sort_color(nums):
    lo, mid, hi = 0, 0, len(nums)-1
    while mid<=hi:
        if nums[mid]==0:
            # Swap 0 to the front region and advance both lo and mid
            nums[lo],nums[mid]=nums[mid],nums[lo]
            mid+=1
            lo+=1
        elif nums[mid]==1:
            # 1 is already in the middle region
            mid+=1
        else:
           # Swap 2 to the back region; re-check the swapped element at mid
           nums[mid],nums[hi]=nums[hi],nums[mid] 
           hi-=1
    return nums

print(sort_color([2,0,2,1,1,0]))
