"""
Problem: Intersection of Two Linked Lists (LeetCode 160)
Approach: Two pointers (`p` starting at `a`, `q` starting at `b`). When a
          pointer reaches the end of its list, redirect it to the head of the
          other list. Both pointers travel `len(a) + len(b)` steps and meet at
          the intersection node (or `None` if there is no intersection).

Time Complexity: O(m + n)
Space Complexity: O(1)
"""

# intersection of 2 list

def intersection (a, b):
    p, q = a, b
    # Switch heads upon reaching the end so both pointers equalize path lengths
    while p is not q :
        p = p.next if p else b
        q = q.next if q else a
    return p
