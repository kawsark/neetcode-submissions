# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:

        left = list1
        right = list2

        if not left:
            return right
        if not right:
            return left
        
        start, tail = ListNode(), None
        start.next = tail
        tail = start

        while left != None and right != None:
            cur = None
            if left.val < right.val:
                cur = left
                left = left.next
            else:
                cur = right
                right = right.next

            tail.next = cur            
            tail = cur

        tail.next = left
        if left == None:
            tail.next = right
    
        return start.next



        