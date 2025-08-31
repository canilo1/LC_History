# Definition for singly-linked list.
class Solution(object):
    def deleteNode(self, node):
       node.val = node.next.val
       node.next = node.next.next
      
        