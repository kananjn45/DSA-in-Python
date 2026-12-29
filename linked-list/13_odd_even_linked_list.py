"""
Problem: Odd Even Linked List (LeetCode 328)
Approach: Partition nodes into two lists using dummy heads (`dummy1` for odd
          positions, `dummy2` for even positions) based on 1-based index `i`.
          Terminate the even list (`tail2.next = None`) and link the end of
          the odd list to the head of the even list (`tail1.next = dummy2.next`).

Time Complexity: O(n)
Space Complexity: O(1)
"""
class ListNode(object):
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
        
#LC 328 - ODD EVEN LINKED LIST

def odd_even_list(head):
    cur = head
    dummy1, dummy2 = ListNode(), ListNode()
    tail1, tail2 = dummy1, dummy2
    i = 1
    while cur:
        if (i % 2 == 0):
            tail2.next = cur
            tail2 = tail2.next
        else:
            tail1.next = cur
            tail1 = tail1.next
        i += 1
        cur = cur.next
    tail2.next = None
    tail1.next = dummy2.next
    return dummy1.next