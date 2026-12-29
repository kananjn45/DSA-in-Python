"""
Problem: Copy List with Random Pointer (LeetCode 138)
Approach: Two-pass Hash Map.
          1. Create a mapping `{original_node: cloned_node}` (seeded with
             `{None: None}` to handle null pointers cleanly).
          2. Wire up `next` and `random` pointers for each cloned node using
             the map.

Time Complexity: O(n)
Space Complexity: O(n) for the hash map
"""
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random

# random pointer copy

def random_pointer(head):
    # Map None -> None so null next/random pointers resolve cleanly
    mp = {None: None}
    p = head
    # Pass 1: clone each node without wiring pointers
    while p :
        mp[p] = Node(p.val)
        p = p.next
    p = head
    # Pass 2: connect next and random pointers on cloned nodes
    while p :
        mp[p].next = mp[p.next]
        mp[p].random = mp[p.random]
        p = p.next
    return mp[head]
