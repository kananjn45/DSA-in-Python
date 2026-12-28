"""
Problem: Reverse Linked List (LeetCode 206)
Approach: Iterative pointer reversal. Maintain `prev` (initially None) and
          `cur` (initially head). At each step, save `cur.next`, point
          `cur.next` back to `prev`, and advance `prev` and `cur`.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# reverse linked list

def reverse_list(head):
    prev, cur = None , head
    while cur:
        # Save next node before reversing the link
        next=cur.next
        # Reverse the current node's pointer
        cur.next=prev
        # Advance prev and cur one step forward
        prev, cur = cur, next
    return prev
