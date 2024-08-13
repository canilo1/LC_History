class Solution(object):
    def insert(self, intervals, newInterval):
        if len(intervals) == 0:
            return [newInterval]

        ModifiedInterval = []
        i = 0
        n = len(intervals)

        # Add all intervals that end before newInterval starts
        while i < n and intervals[i][1] < newInterval[0]:
            ModifiedInterval.append(intervals[i])
            i += 1

        # Merge all overlapping intervals into newInterval
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        ModifiedInterval.append(newInterval)

        # Add the rest of the intervals
        while i < n:
            ModifiedInterval.append(intervals[i])
            i += 1

        return ModifiedInterval
