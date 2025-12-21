# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        DummyNode = ListNode(0)
        DummyNode.next = head
        Slow = DummyNode
        Fast = DummyNode
        Counter = 0
        while Counter<n:
            Fast = Fast.next
            Counter+=1
        while Fast and Fast.next:
            Fast = Fast.next
            Slow = Slow.next
        Slow.next = Slow.next.next
        return DummyNode.next
