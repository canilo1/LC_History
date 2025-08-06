class Solution(object):
    def missingNumber(self, nums):
        #Understand:
            #We want to see if we missing a number from the lenght so if it was
        #Match
            #Linear Search, Sorting and Counting 
            #Checking
        #Plan
        # We add a dictionary
        # If we sort this, lets say we have it ordered [0,n] 
        # We iterate through the loop
        # If the next index is not one higher then the previous index then that means that the next element is missing
        # we return that
        nums.sort()
        counter = 0
        if(nums[0]!= 0):
            return 0
        while counter < len(nums) - 1:
            print('This is the counter',counter)
            print("This is nums[counter]", nums[counter],"This is nums[counter+1]",nums[counter+1])
            if nums[counter] + 2 == nums[counter + 1]  :
                return nums[counter] + 1
            counter +=1
        return nums[len(nums)-1]+1



