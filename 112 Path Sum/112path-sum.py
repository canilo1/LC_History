# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def hasPathSum(self, root, targetSum):
        if root is None: # this checks if theres none
            return False
        if root.left is None and root.right is None: # checking if there is no children 
            return root.val == targetSum
    # left branch check
        left = self.hasPathSum(root.left, targetSum - root.val)
   
    # right branch check
        right = self.hasPathSum(root.right, targetSum - root.val)
    
        if(left == True):
            return left
        elif(right == True):
            return True
        else:
            return False

        