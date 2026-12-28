"""
Problem: Linked List Cycle II (LeetCode 142)
Approach: Floyd's Cycle Detection. First detect the meeting point of `slow` and
          `fast`. Then start a pointer `p` at `head` and move both `p` and
          `slow` one step at a time—their meeting point is the cycle start.

Time Complexity: O(n)
Space Complexity: O(1)
"""

#LC 142 - Cycle start of linked list
def cycle_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            # Reset p to head; p and slow meet at the cycle entry node
            p=head
            while p is not slow:
                p, slow = p.next, slow.next
            return p
    return None
