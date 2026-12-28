"""
Problem: Reverse Linked List II (LeetCode 92)
Approach: Use a `dummy` node before `head` to handle `left == 1` cleanly.
          Move `prev` to the node just before `left`, then repeatedly extract
          `cur.next` (`nxt`) and insert it right after `prev` for
          `right - left` iterations.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next

#reverse a sublist

def rev_sub_list(head, left, right):
    dummy = ListNode(0,head)
    prev = dummy
    # Advance prev to the node immediately preceding position `left`
    for _ in range(left - 1):
        prev=prev.next
    cur = prev.next
    # Perform head-insertion of `nxt` after `prev` (right - left) times
    for _ in range(right-left):
        nxt = cur.next
        cur.next = nxt.next
        nxt.next = prev.next
        prev.next = nxt
    return dummy.next
