"""
Problem: Rotate Array (LeetCode 189)
Approach: Three-reversal in-place trick.
          1. Reverse the entire array.
          2. Reverse the first `k` elements.
          3. Reverse the remaining `n - k` elements.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

def rotate(nums, k):
    n=len(nums)
    # Handle k >= n
    k%=n
    def rev(l,r):
        while(l<r):
            nums[l],nums[r]=nums[r], nums[l]
            l+=1
            r-=1
    # Reverse whole array, then first k elements, then remaining elements
    rev(0,n-1)
    rev(0,k-1)
    rev(k,n-1)
    return nums

print(rotate([1,2,3,4,5,6,7],3))
