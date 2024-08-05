class Solution(object):
    def kthDistinct(self, arr, k):
        count = 0
        distinctstringArray = []
        for x in arr:
            count += 1
            if arr.count(x) == 1:
                k -= 1
                distinctstringArray.append(x)
                if k == 0:
                    return distinctstringArray[-1]
        return ""

