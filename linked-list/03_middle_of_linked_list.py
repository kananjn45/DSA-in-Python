"""
Problem: Middle of the Linked List (LeetCode 876)
Approach: Fast & Slow Pointers (Floyd's Tortoise and Hare). Move `slow` by 1
          step and `fast` by 2 steps. When `fast` reaches the end, `slow` is
          at the middle node (the second middle node for even lengths).

Time Complexity: O(n)
Space Complexity: O(1)
"""

# LC - 876 MIDDLE NODE OF LINKED LIST

def middle_node(head):
    slow = fast = head
    # Fast moves 2x speed; when it finishes, slow is at the midpoint
    while fast and fast.next:
        slow=slow.next
        fast=fast.next.next
    return slow
