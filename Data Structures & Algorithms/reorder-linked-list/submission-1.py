# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        1. go through the list to find the length
        2. find the mid node
        3. revert the nodes after mid node
        4. merge two linked list
        """

        count = 0
        curr = head
        while curr:
            count += 1
            curr = curr.next

        midInd = count // 2

        mid = None
        curr = head
        ind = 0
        while ind <= midInd:
            if ind == midInd:
                mid = curr            
            ind += 1
            curr = curr.next
        
        revertMid = None
        prev = None
        curr = mid.next
        mid.next = None
        nex = None
        while curr:
            nex = curr.next
            curr.next = prev
            prev = curr
            curr = nex
        revertMid = prev

        newHead = None
        curr = None
        pt1 = head
        pt2 = revertMid
        while pt1 or pt2:
            if pt1:
                if curr:
                    curr.next = pt1
                else:
                    newHead = curr
                curr = pt1
                pt1 = pt1.next
            
            if pt2:
                curr.next = pt2
                curr = pt2
                pt2 = pt2.next

        return newHead

