"""
Problem: Subarray Sum Equals K (LeetCode 560)
Approach: Prefix Sum + Hash Map. Maintain a running prefix sum `run` and store
          frequencies of seen prefix sums in `seen`. If `run - k` has been seen
          before, those many subarrays ending at the current index sum to k.

Time Complexity: O(n)
Space Complexity: O(n) for the hash map
"""

# Prefix sum + hash map: subarray sum equals K

def sum_subarray(nums,k):
    # Base case: prefix sum 0 occurs once before processing any elements
    seen = {0:1}
    run=ans=0
    
    for i in nums:
        run+=i
        # Count subarrays ending here with sum == k
        ans+=seen.get(run-k,0)
        
        # Record current running prefix sum frequency
        seen[run]=seen.get(run,0)+1
    return ans

print(sum_subarray([3,4,-7,2,5],7))
