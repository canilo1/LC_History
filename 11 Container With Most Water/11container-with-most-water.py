class Solution(object):
    def maxArea(self, height):
        LP = 0
        RP = len(height) -1 
        maxValue = 0
        while LP<RP:
            width = (RP+1) - (LP+1)
            length = min(height[LP],height[RP])
            area = width*length
            maxValue = max(maxValue,area) 
            if height[LP]<height[RP]:
                LP+=1
            else:
                RP-=1
        return maxValue


        