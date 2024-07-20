class Solution:
    def merge(self, intervals):
        # Sort the intervals based on the start time
        intervals.sort()
        
        merged = []
        for interval in intervals:
            # if the list of merged intervals is empty or if the current interval
            # does not overlap with the previous one, simply append it.
            if not merged or merged[-1][1] < interval[0]:
                merged.append(interval)
            else:
                # otherwise, there is overlap, so we merge the current and previous intervals.
                merged[-1][1] = max(merged[-1][1], interval[1])
        
        return merged
