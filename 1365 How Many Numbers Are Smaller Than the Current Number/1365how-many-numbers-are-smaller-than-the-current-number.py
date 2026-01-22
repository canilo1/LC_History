class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        new_array = []
        counter = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if(nums[j]!= nums[i] and nums[j]<nums[i]):
                    counter+=1
            new_array.append(counter)
            counter = 0
        return new_array

            

            

        