class Solution(object):
    #UMPIRE:
        #Understand:
        #WE want to shuffle the array into pairs using the n keyword 
        #Match:
        #PairsSum 
        #2Pointer
        #BuildingBlocks:
        #2-Pointer:
        #while loop 
        #condition(the distance between 2 pointers)
        #Incrementing the Pointers 
        #Need a new array 
        #Initilize Dictionary(using the seen method)
        #PsuedoCode:
            #Initilize The Pointers:
            #Initilize a new array 
         #while loop
            #condition 1: Ditance cant be less than n
            #Condition 2: If Distance is greater than n then we move the right pointer 
                        #Append to the array 
            #return the array 
    def shuffle(self, nums, n):
        LP,RP = 0, len(nums)-1
        new_array = []
        while abs(LP-RP)>=n:
            if(abs(LP-RP)>n):
                RP-=1
            elif(abs(LP-RP)== n):
                new_array.append(nums[LP])
                new_array.append(nums[RP])
                
                LP+=1
                RP = len(nums)-1
            else:
                break 
        return new_array





        



            


        