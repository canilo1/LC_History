# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution(object):
    def hasCycle(self, head):
        NodeDictionary = {}
        CurrentNode = head
        while CurrentNode and CurrentNode.next:
            if(CurrentNode not in NodeDictionary):
                NodeDictionary[CurrentNode] = CurrentNode
                CurrentNode = CurrentNode.next
            else:
                return True
        return False 

        