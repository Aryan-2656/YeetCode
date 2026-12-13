# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        og = head

        while og is not None and og.next is not None:

            if og.next.val == og.val:
                temp = og.next
                og.next = temp.next
                temp.next = None
            else:
                og = og.next
        return head
        