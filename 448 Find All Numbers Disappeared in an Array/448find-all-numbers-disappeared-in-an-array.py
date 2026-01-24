class Solution(object):
    #UMPIRE:
    #Understand:
    #
    freq_map = {}
    def findDisappearedNumbers(self, nums):
        new_array = [1]
        currNum = 1
        nums.sort()
        index = 0
        for currNum in range(currNum,len(nums)):
            currNum+=1
            new_array.append(currNum)
        difference_a_b = list(set(new_array) - set(nums))
        return difference_a_b

                

  