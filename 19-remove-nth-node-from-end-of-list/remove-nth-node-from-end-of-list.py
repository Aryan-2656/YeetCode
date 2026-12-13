# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if head is None:
            return None

        if head.next is None and n == 1:
            return None 

        first = head
        second = head

        for _ in range(n):
            first = first.next

        while first is not None and first.next is not None:
            first = first.next
            second = second.next

        # this is for when the nth last element is the first element of the list in which case the pointer 'first' ends up being None due to the headstart from the while loop
        if first is None:
            head = second.next
            second.next = None
            return head

        temp = second.next
        second.next = temp.next
        temp.next = None
        return head
        

        