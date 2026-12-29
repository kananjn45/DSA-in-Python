"""
Problem: Plus One (LeetCode 66)
Approach: Iterate from the last digit backward. If a digit is less than 9,
          increment it and return immediately. Otherwise set it to 0 and
          continue the carry. If all digits were 9, prepend 1.

Time Complexity: O(n)
Space Complexity: O(1) in-place (O(n) only when a new leading 1 is prepended)
"""

# plus one

def plus_one(nums):
    # Traverse digits from right to left
    for i in range(len(nums)-1,-1,-1):
        if nums[i] < 9:
            nums[i] +=1
            return nums
        else:
            # Carry over to the next more significant digit
            nums[i]=0
    # All digits were 9 (e.g., [9, 9] -> [1, 0, 0])
    return [1] + nums
