class Solution(object):
    def twoSum(self, nums, target):
        count1 = 0
        count2 = count1
        curr_sum = 0
        set(nums)
        while count1 < len(nums):
            while count2 < len(nums) -1 :
                count2+=1
                curr_sum = nums[count1] + nums[count2]
                if(curr_sum == target):
                    return [count1,count2]
            count1+=1
            count2 = count1 
            curr_sum = 0


            
            
                
    
