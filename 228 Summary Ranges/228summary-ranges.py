class Solution(object):
    def summaryRanges(self, nums):
        LP = 0
        resArray = []

        while LP < len(nums):
            subArray = [nums[LP]]

            # While the next number exists and is consecutive, keep appending
            while LP + 1 < len(nums) and nums[LP] + 1 == nums[LP + 1]:
                LP += 1
                subArray.append(nums[LP])

            # Format the block
            if len(subArray) == 1:
                resArray.append("{}".format(subArray[0]))
            else:
                resArray.append("{}->{}".format(subArray[0], subArray[-1]))

            LP += 1

        return resArray
