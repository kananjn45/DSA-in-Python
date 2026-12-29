"""
Problem: Reorder List (LeetCode 143)
Approach: 1. Find the middle node using Fast & Slow pointers.
          2. Split the list into two halves and reverse the second half.
          3. Interleave (merge) nodes alternately from the first and reversed
             second halves in-place.

Time Complexity: O(n)
Space Complexity: O(1) in-place
"""

# LC 143 - reorder list

def reorder(head):
    # Step 1: Find the end of the first half
    slow = fast = head
    while fast.next and fast.next.next:
        slow, fast = slow.next, fast.next.next
    
    # Step 2: Split and reverse the second half
    second, slow.next = slow.next, None
    prev = None
    while second:
        nxt = second.next
        second.next = prev
        prev, second = second, nxt
    
    # Step 3: Merge first and reversed second halves alternately
    first, second = head, prev
    while second:
        n1, n2 = first.next, second.next
        first.next = second
        second.next = n1
        first, second = n1, n2
