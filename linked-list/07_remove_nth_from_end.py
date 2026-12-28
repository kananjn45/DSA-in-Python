"""
Problem: Remove Nth Node From End of List (LeetCode 19)
Approach: Two pointers (`slow` and `fast`) starting at a `dummy` node before
          `head`. Advance `fast` by `n` steps, then move both together until
          `fast.next` is None. `slow` will be right before the target node.

Time Complexity: O(L) where L is the length of the linked list (single pass)
Space Complexity: O(1)
"""
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

# LC 19 - Remove the nth from end

def remove_n(head, n):
    dummy=ListNode(0,head)
    slow = fast = dummy
    # Create a gap of n nodes between slow and fast
    for _ in range(n):
        fast = fast.next
    # Move both until fast reaches the last node
    while fast.next:
        slow=slow.next
        fast=fast.next
    # Skip the nth node from the end
    slow.next=slow.next.next
    return dummy.next
