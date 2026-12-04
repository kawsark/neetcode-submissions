# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        start = ListNode()
        start.next = head
        a, b = start, start
        while a != None and b != None:
            a = a.next
            b = b.next
            if b:
                b = b.next
            else:
                return False
            
            if a is b:
                return True
        
        return False