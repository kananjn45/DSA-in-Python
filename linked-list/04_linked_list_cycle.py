"""
Problem: Linked List Cycle (LeetCode 141)
Approach: Floyd's Cycle Detection (Fast & Slow Pointers). Advance `slow` by 1
          and `fast` by 2; if there is a cycle, they are guaranteed to meet.

Time Complexity: O(n)
Space Complexity: O(1)
"""

# LC - 141 has cycle of linked list or not

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast=fast.next.next
        # Pointers meet inside the cycle
        if slow is fast:
            return True
    return False
