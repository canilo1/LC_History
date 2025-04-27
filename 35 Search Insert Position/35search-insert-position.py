class Solution(object):
    def searchInsert(self, nums, target):
        print(target in nums)
        if target in nums:
            return nums.index(target)
        else:
            for index,number in enumerate(nums):
                print("This is index", index, "This is number", number )
                if(number>=target):
                    return index
                elif(number<target and len(nums) == index+1 ):
                    return index+1
                
                


        