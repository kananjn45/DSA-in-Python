"""
Problem: 3Sum (LeetCode 15)
Approach: Sort the array, fix `nums[i]` as the first element (skipping
          duplicates and breaking early when `nums[i] > 0`), then use
          opposite-direction Two Pointers (`l`, `r`) to find pairs summing to
          `-nums[i]` while skipping duplicate values for `l` and `r`.

Time Complexity: O(n^2)
Space Complexity: O(1) extra space (excluding sorting/output)
"""

# LC 15 - THREE SUM

def three_sum(nums):
    nums.sort()
    res = []
    for i in range(len(nums)-2):
        # Skip duplicate first elements
        if i>0 and nums[i] == nums[i-1]:
            continue
        # Since array is sorted, no triplet can sum to 0 once nums[i] > 0
        elif nums[i]>0:
            break
        l, r = i+1, len(nums)-1
        while l < r:
            sum = nums[i]+ nums[l]+ nums[r]
            if sum < 0:
                l += 1
            elif sum > 0:
                r -= 1
            else:
                res.append([nums[i],nums[l],nums[r]])
                l+=1
                r-=1
                
                # Skip duplicate second and third elements
                while l<r and nums[l] == nums[l-1]:
                    l += 1
                while l<r and nums[r] == nums[r+1]:
                    r -= 1
    return res
