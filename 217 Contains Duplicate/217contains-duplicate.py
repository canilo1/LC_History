class Solution(object):
    def containsDuplicate(self, nums):
            if(len(set(nums)) == len(nums)):
                return False
            Seen = {}
            for Number in nums:
                if(Number not in Seen):
                    Seen[Number] = 1
                else:
                    Seen[Number]+=1
                    if(Seen[Number] == 2):
                        return True



