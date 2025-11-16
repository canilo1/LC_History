# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        #Understand:
        #When its thesame tree it has t o be the same value and same place 
        #Plan:
            #Building Blocks
            #we have to traverse the tree 
            #We have to have some sort of condition, if they are in the wrong spot or worong value then we just return false 
            #return True 
        #implement:
        if p is None and q is None:
            return True
        elif(p is None  or q is None):
            return False 
        elif(p.val!= q.val):
            return False 
        else:
            Left = self.isSameTree(p.left,q.left)
            Right = self.isSameTree(p.right,q.right)
        return Left and Right 


        


            
            
        