"""
Problem: Find the Duplicate Number (LeetCode 287)
Approach: Floyd's Cycle Detection (Tortoise and Hare) treating `nums` as an
          implicit linked list where `i -> nums[i]`.
          1. Advance `slow` by 1 step and `fast` by 2 steps until they meet
             inside the cycle.
          2. Reset `slow` to `nums[0]` and move both 1 step at a time until
             they meet at the cycle entrance (the duplicate number).

Time Complexity: O(n)
Space Complexity: O(1)
"""

#LC 287
def findDuplicate(self, nums):
    slow = fast = nums[0]
    # Phase 1: Find the intersection point inside the cycle
    while True :

        slow = nums[slow]
        fast = nums[nums[fast]]

        if slow == fast:
            break
        
    # Phase 2: Find the entrance to the cycle (duplicate value)
    slow = nums[0]

    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
        
    return slow
