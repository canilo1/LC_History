class Solution(object):

    #we can allow one duplicate only and one missing Number 

    def findErrorNums(self, nums):
        freq_map = {}
        nums.sort()
        i = 1
        missingNumber = 0
        for number in nums:
            if number in freq_map:
                freq_map[number]+=1
            else:
                freq_map[number] = 1
            if(i not in freq_map):
                missingNumber = i
            i+=1
        max_key = max(freq_map, key=freq_map.get)
        return [max_key,missingNumber]

           




