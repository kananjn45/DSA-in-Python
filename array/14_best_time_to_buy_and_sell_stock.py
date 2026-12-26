"""
Problem: Best Time to Buy and Sell Stock (LeetCode 121)
Approach: Kadane's Algorithm on daily price differences (`nums[i+1] - nums[i]`).
          Track the maximum subarray sum of consecutive price changes to find
          the best single buy-sell profit.

Time Complexity: O(n)
Space Complexity: O(1)
"""

#best time to buy and sell stock

def max_profit(nums):
    cur=best=0
    for i in range(len(nums)-1):
        x= nums[i+1] - nums[i]
        # Extend current profit streak or start fresh from today's diff
        cur = max(x,cur+x)
        best = max(best,cur)
    return best

print(max_profit([7,1,5,3,6,4]))
