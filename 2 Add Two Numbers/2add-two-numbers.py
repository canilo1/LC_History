
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        Sum1 = 0
        Sum2 = 0
        Count1 = 0
        Count2 = 0

        while l1:
            Sum1 += l1.val * pow(10, Count1)
            Count1 += 1
            l1 = l1.next

        while l2:
            Sum2 += l2.val * pow(10, Count2)
            Count2 += 1
            l2 = l2.next

        TotalSum = Sum1 + Sum2
        TotalSumString = str(TotalSum)[::-1]

        head = ListNode(int(TotalSumString[0]))
        current = head

        for char in TotalSumString[1:]:
            current.next = ListNode(int(char))
            current = current.next

        return head  # ✅ returning the correct type now
