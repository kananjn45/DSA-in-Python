"""
Problem: Majority Element (LeetCode 169)
Approach: Boyer-Moore Voting Algorithm. Maintain a candidate `cand` and a
          balance `count`. When `count` drops to 0, adopt the current element
          as the new candidate; increment on match, decrement otherwise.

Time Complexity: O(n)
Space Complexity: O(1)
"""

# boyer moore voting : majority element

def majority_votes(nums):
    cand, count = None, 0
    for x in nums:
        # Reset candidate when previous votes cancel out
        if count == 0 :
            cand = x
        if x == cand :
            count +=1
        else:
            count-=1
    return cand

print(majority_votes([1,2,1,2,1,1,1,2,2,2,2])) 
