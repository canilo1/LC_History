# Definition for singly-linked list.
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution(object):
    def removeElements(self, head, val):
        Current = head
        if head is None:
            return None
        DummyNode = ListNode(0)
        DummyNode.next = head
        Current = DummyNode
        while Current.next:
            if(Current.next.val == val):
                Current.next = Current.next.next
            else:
                Current = Current.next
        return DummyNode.next