"""
Problem: Remove Duplicates from Sorted List (LeetCode 83)
Approach: Two pointers (`prev` and `cur`). Traverse the sorted linked list;
          whenever `prev.val == cur.val`, skip `cur` by advancing `cur` and
          updating `prev.next = cur`. Otherwise advance both pointers.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# Remove duplicates from sorted linked list

def remove_duplicates(head):
    if not head or not head.next:
        return head
    prev, cur = head, head.next
    while cur:
        # Duplicate found: bypass cur
        if prev.val == cur.val: 
            cur = cur.next
            prev.next = cur

        # Distinct value: advance both pointers
        else:
            prev = prev.next
            cur = cur.next
    return head
