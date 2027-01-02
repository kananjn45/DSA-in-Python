"""
Problem: Valid Palindrome (LeetCode 125)
Approach: Opposite-direction Two Pointers (`l`, `r`). Skip non-alphanumeric
          characters from both ends, then compare lowercase characters.

Time Complexity: O(n)
Space Complexity: O(1)
"""

#LC-125 PALINDROME STRING

def palindrome_str(s):
    l, r = 0, len(s)-1
    while l < r :
        # Skip non-alphanumeric characters from left and right
        while l<r and not s[l].isalnum():
            l+=1
        while l<r and not s[r].isalnum():
            r-=1
        # Case-insensitive character comparison
        if s[l].lower() != s[r].lower():
            return False
        l+=1
        r-=1
    return True
