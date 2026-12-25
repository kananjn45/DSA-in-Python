"""
Problem: Maximum Subarray / Kadane's Algorithm (LeetCode 53)
Approach: Kadane's Algorithm. At each element `x`, decide whether to extend the
          current subarray (`cur + x`) or start a new subarray at `x`, and track
          the maximum sum seen so far in `best`.

Time Complexity: O(n)
Space Complexity: O(1)
"""

#kadane algorithm - maximum salary 

def kadane(nums):
    # Initialize current and best subarray sums with the first element
    cur=best=nums[0]
    for x in nums[1::]:
        # Either extend the previous subarray or start fresh from x
        cur = max(x,cur+x)
        best = max(best,cur)
    return best

print(kadane([-2,1,-3,4,-1,2,1,-5,4]))
