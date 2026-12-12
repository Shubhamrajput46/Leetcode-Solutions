class Solution:
    def addTwoNumbers(self, l1, l2):

        head = ListNode(0)
        current = head
        carry = 0

        while l1 is not None or l2 is not None or carry != 0:

            num1 = 0
            num2 = 0

            if l1 is not None:
                num1 = l1.val
            else:
                num1 = 0

            if l2 is not None:
                num2 = l2.val
            else:
                num2 = 0

            total = num1 + num2 + carry

            digit = total % 10
            carry = total // 10

            newNode = ListNode(digit)
            current.next = newNode
            current = current.next

            if l1 is not None:
                l1 = l1.next

            if l2 is not None:
                l2 = l2.next

        return head.next
