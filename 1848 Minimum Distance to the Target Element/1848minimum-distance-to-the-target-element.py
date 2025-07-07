class Solution(object):
    def getMinDistance(self, nums, target, start):
        # Understand the problem 
        # What do you mean by minimized? abs(i-start)
        # We are given a interger array we are going to start at the paramater start, then continue from there excluding the left side of start
        # From there we will keep going through the loop untill we find the target once we find the target then we would return abs(i-start)
        # Since we know its guranteed we dont have to do any edge cases where if we cant find it. 

        # P
        # WE will initlize variable min_distance to none(this will be our storage of minimumDistances)
        # WE will iterate through the loop using a for loop starting from index 0
        #     In the loop we are going to check if current element of i is  the target 
        #         If it is we check that minimumDistance is null
        #             If the minimum distance is null then the minimumDistance is the distance from the current element to start
        #         else if its not null then we will compare the distances and whichever one has minimum will  be the new variable 
        # return that said variable
        min_distance = None
        for i in range(len(nums)):
            if( nums[i] == target and  min_distance is None):
                min_distance = abs(i-start)
            elif(nums[i] == target and min_distance != None):
                if(abs(i-start)<min_distance):
                    min_distance = abs(i-start)

        return min_distance

