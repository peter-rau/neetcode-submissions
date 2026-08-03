# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        HEAD -> [1] -> [2] -> [3]

        prev -> [1]
        curr -> [2]

        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

        """
        newHead = None

        if not head:
            return None

        prev = None
        curr = head
        nex = None

        while curr != None:
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex
        
        newHead = prev

        return newHead
        



