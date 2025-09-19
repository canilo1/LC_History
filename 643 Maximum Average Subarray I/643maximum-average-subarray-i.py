class Solution(object):
    def findMaxAverage(self, nums, k):
        curr = best = sum(nums[:k])   # first window sum
        for r in range(k, len(nums)):
            curr = curr + nums[r] - nums[r-k]  # slide the window
            best = max(best, curr)             # keep the best sum
        return float(best) / k   # divide once at the end
