class Solution(object):
    def maxOperations(self, nums, k):
        nums.sort()
        print("This is newnums",nums)
        num_pairs = 0
        LP = 0
        RP = len(nums) - 1
        while LP<RP:
            if(nums[LP] + nums[RP] == k):
                num_pairs+=1
                LP+=1
                RP-=1
            elif((nums[LP] + nums[RP])>k):
                RP-=1
            elif((nums[LP] + nums[RP])<k):
                LP+=1
        return num_pairs
