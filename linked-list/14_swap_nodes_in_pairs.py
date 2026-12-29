"""
Problem: Swap Nodes in Pairs (LeetCode 24)
Approach: Use a `dummy` node before `head` and `prev` pointer to swap adjacent
          pairs (`a`, `b`) in-place. Rewire `b.next = a`, `a.next = c`, and
          `prev.next = b`, then advance `prev`, `a`, and `b` to the next pair.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
# LC 24

def swap_pairs(head):
    if not head :
        return None
    dummy = ListNode(0, head)
    a, b = head, head.next
    prev = dummy
    while b: 
        # Save the start of the next pair and swap (a, b)
        c = b.next
        b.next = a
        a.next = c
        prev.next = b
        # Advance pointers to the next pair
        prev = a
        a = a.next
        b = a.next if a else None
    return dummy.next
