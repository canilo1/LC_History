# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# Understand:
# We are to search the tree, looking for val, if we find it we return the subtree root of it 
# Plan:
# We keep going to the BST untill we find the the value, when we do we Initlize a new Linked List, THis linked List will get the val as the head, and then the left and what not creating it, then once that goes to the end, we return that linked List

class Solution(object):
    def searchBST(self, root, val):
        if root is None:
            return None
        if(root.val == val):
            return root
        if val<root.val:
            return self.searchBST(root.left,val)
        else:
            return self.searchBST(root.right,val)
            
