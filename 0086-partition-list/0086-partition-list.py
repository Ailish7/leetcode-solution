# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        line_1 = ListNode(None)
        ans = line_1
        line_2 = ListNode(None)
        CP = line_2
       
        while head:
         
            if head.val < x:
                line_1.next = head
                line_1 = line_1.next
          
            else:
                line_2.next = head
                line_2 = line_2.next
            head = head.next
       
        line_1.next = CP.next
        line_2.next = None
        return ans.next