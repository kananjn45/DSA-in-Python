"""
Problem: Merge Two Sorted Lists (LeetCode 21)
Approach: Use a dummy head node and a `tail` pointer. Repeatedly attach the
          smaller of `a` and `b` to `tail.next` and advance that list, then
          attach any remaining nodes (`a or b`).

Time Complexity: O(m + n)
Space Complexity: O(1)
"""

#LC 21 - Merge 2 sorted list

def merge_sorted_list(a,b):
    dummmy= tail = ListNode()
    # Compare heads of both lists and append the smaller node
    while a and b:
        if a.val <=b.val:
            tail.next, a = a, a.next
        else :
            tail.next, b = b, b.next
        tail=tail.next
    # Attach whichever list still has remaining nodes
    tail.next = a or b
    return dummy.next
