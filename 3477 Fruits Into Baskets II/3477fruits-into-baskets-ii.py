class Solution(object):
    def numOfUnplacedFruits(self, fruits, baskets):
        #Understand:
            #So we are given two arrays
            #Then from there we are asked if fruits can fit into baskets it goes form left to right
            #So bassicly we are going to be checking if  the fruit elemeent can fit into the basket element 
            #And then the remaining space will be the thing returning 
        #Match:
            #2 Pointers maybe? 
         # [4,2,5] => [2,4,5] [3,5,4] => [3,4,5]

        # [3,6,1]=>[1,3,6]      [6,4,7] => [4,6,7] 
        #Plan:
        #Initate a dictionary this will keep track of fruits that are in the basket already
        #Initlize a unplaced variable that will have the length of the basket
        # Iterate through the fruit, with i 
        # Then when we go through the inner loop which will be basket
        # we check if the fruit element basket is greater than equal to, if its equal to then we will add it to the dictionary if not, then we continue iterating 
        # At the same time decrementing our unplaced by 1 if it greater than or equal to 
        inArray = []
        unplaced = len(fruits)
        for fruit in range(len(fruits)):
            FruitTesting = fruits[fruit]
            for basket in range(len(baskets)):
                if(FruitTesting<=baskets[basket] and  basket not in inArray):
                    inArray.append(basket)
                    break
           
        return (unplaced -len(inArray))

       


#Run it through here: 
    #fruits = [6,5] baskets = [3,5]
    # Seen = {}
    # []

       

        