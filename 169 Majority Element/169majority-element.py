class Solution(object):
    def majorityElement(self, nums):
        freq = {}
        for index,number in enumerate(nums):
            if number not in freq:
                freq[number] = 1
            else:
                freq[number]+=1
        return max(freq, key=freq.get)