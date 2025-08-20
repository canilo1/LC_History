class Solution(object):
    def topKFrequent(self, nums, k):
        seen = {}
        resultArray = []

        # Count frequencies
        for number in nums:
            seen[number] = seen.get(number, 0) + 1

        # Pop top k frequent elements
        for _ in range(k):
            topKey = max(seen, key=seen.get)
            resultArray.append(topKey)
            seen.pop(topKey)   # remove it so next max works

        print("This is the resultArray", resultArray)
        return resultArray
