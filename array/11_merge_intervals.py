"""
Problem: Merge Intervals (LeetCode 56)
Approach: Sort intervals by start time, then iterate and merge overlapping
          intervals (`s <= out[-1][1]`) by extending the end to `max(out[-1][1], e)`.

Time Complexity: O(n log n) due to sorting
Space Complexity: O(n) for the output list
"""

# intervals

def intervals(interval):
    # Sort intervals by their start coordinate
    interval.sort(key=lambda x :x[0])
    out = [interval[0][:]]
    for s,e in interval[1:]:
        # Overlapping with the last merged interval
        if s <= out[-1][1]:
            out[-1][1]=max(out[-1][1],e)
        else:
            out.append([s,e])
    return out

print(intervals([[1,3],[2,5],[4,8],[9,11],[15,18]]))
