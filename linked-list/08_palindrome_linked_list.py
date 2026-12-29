"""
Problem: Palindrome Linked List (LeetCode 234)
Approach: Find the middle node using Fast & Slow pointers, reverse the second
          half of the list in-place, then compare the first half and reversed
          second half node by node.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# LC 234 palindrome list

def palindrome(head):
    # Step 1: Find the middle of the linked list
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    # Step 2: Reverse the second half starting from slow
    prev = None
    while slow:
        nxt = slow.next
        slow.next = prev
        prev, slow = slow, nxt
    
    # Step 3: Compare both halves
    a, b = head, prev
    while b:
        if a.val != b.val :
            return False
        a,b = a.next, b.next
    return True
