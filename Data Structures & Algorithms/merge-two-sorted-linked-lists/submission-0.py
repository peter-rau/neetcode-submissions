# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def __init__(self):
        self.head = None
        self.curr = None

    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        pt1 = list1
        pt2 = list2

        def add(node):
            if self.curr:
                self.curr.next = node
            else:
                self.head = node
            self.curr = node

        while pt1 or pt2:
            if pt1 and pt2:
                if pt1.val <= pt2.val:
                    add(pt1)
                    pt1 = pt1.next
                else:
                    add(pt2)
                    pt2 = pt2.next
        
            elif pt1:
                add(pt1)
                pt1 = pt1.next
            
            elif pt2:
                add(pt2)
                pt2 = pt2.next
        
        return self.head





