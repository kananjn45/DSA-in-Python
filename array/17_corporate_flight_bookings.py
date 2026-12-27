"""
Problem: Corporate Flight Bookings (LeetCode 1109)
Approach: Difference Array. For each 1-indexed booking `[l, r, v]`, add `v`
          at `diff[l - 1]` and subtract `v` at `diff[r]` in O(1) time. Then
          compute the running prefix sum over `diff` to get total seats per flight.

Time Complexity: O(b + n) where b is len(bookings) and n is number of flights
Space Complexity: O(n)
"""

def flight_book(bookings, n):
    diff=[0]*(n+1)
    # Apply 1-indexed range updates in O(1) per booking
    for l, r, v in bookings:
        diff[l-1]+=v
        diff[r]-=v
    out=[]
    run=0
    # Reconstruct seat counts via prefix sum
    for i in range(len(diff)-1):
        run += diff[i]
        out.append(run)
        
    return out

print(flight_book([[1,2,10],[2,3,20],[2,5,25]],5))
