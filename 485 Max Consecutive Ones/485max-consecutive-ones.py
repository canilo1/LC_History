class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        maxCounter = 0
        Counter = 0
        for i in range(len(nums)):
            if(nums[i] == 0):
                Counter = 0
            elif(nums[i]== 1):
                Counter+=1
                maxCounter = max(maxCounter,Counter)
        return maxCounter
                