class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        # Understand:
        #     We are given a integer array flower beds containing 0's and 1's 
        #     where 0 means there is no flower and 1 means its not empty
        #     We are also given in integer n, so like can 3 flowers fit into this flower bed withought it violating
        #     the rule itself 
        #     How are we going to check if the adjacent is empty?


        #     [1,0,0,0,1] n = 1
        #     array is 5 and there are 3 spots that are zeros 
        #     3-1 = 2 if its less than 2 its not possible 
        #     Once we get that out of the way 

        #     [1,0,0,0,0,1] n= 2

        #     if the current element plus 1 is not empty or 
        #     the  previous or behiund element is not empty then it cant be valid 


        #         [1,0,0,0,0,1] n= 2

        #         current index is 1
        #         the current element plus 1 is not empty since its the starting thats it 
        #         current index is 1 element is zero  then we check if the previous is zero, its not and future element is also zero it is but it doesnt matter
        #         current index is 2 elemeent is zero then check if the previous is zero and the future element is also zero it is so we increment our FlowersAvialable to plot to 1,
        #         current index is 3 elemenet is zero then check if the previous is zero it is and the future element is also zero it is, so we increment our FlowersAvilable to plot to 1
        #         Since flowers avialble to plot is now equal to n then we return true
        Flowers_Available = 0
        for i in range(len(flowerbed)):
            if n == 0:
                return True
            if flowerbed[i] == 0:
                if (i == 0 or flowerbed[i - 1] == 0) and (i == len(flowerbed) - 1 or flowerbed[i + 1] == 0):
                    flowerbed[i] = 1
                    Flowers_Available += 1
                if Flowers_Available >= n:
                    return True
        return False



















            
