# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        if(head == None):
            return None
        else:
            curr = head 
            next_node = curr.next
          
            while curr and next_node:
             
                if(curr.val == next_node.val):
                    curr.next = next_node.next
                    next_node = next_node.next
                else:
                    curr = curr.next
                    next_node = next_node.next
            return head