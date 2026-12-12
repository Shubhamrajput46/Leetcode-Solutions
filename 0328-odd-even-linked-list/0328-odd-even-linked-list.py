class Solution:
    def oddEvenList(self, head):

        if head is None:
            return head

        odd = head
        even = head.next
        evenHead = even

        while even is not None and even.next is not None:

            odd.next = even.next
            odd = odd.next

            even.next = odd.next
            even = even.next

        odd.next = evenHead

        return head
        